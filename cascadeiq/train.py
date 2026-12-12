"""Optional DistilBERT sequence-classification fine-tuning with PEFT LoRA."""
import argparse, json
from pathlib import Path
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--data",required=True); parser.add_argument("--output",required=True)
    parser.add_argument("--rank",type=int,default=8,choices=[4,8,16]); args=parser.parse_args()
    try:
        import pandas as pd
        from datasets import Dataset
        from transformers import AutoTokenizer,AutoModelForSequenceClassification,TrainingArguments,Trainer
        from peft import LoraConfig,TaskType,get_peft_model
        from sklearn.model_selection import train_test_split
    except ImportError as exc:
        raise SystemExit("Install optional ML packages: torch, transformers, datasets, peft, pandas, scikit-learn") from exc
    frame=pd.read_csv(args.data)
    if not {"text","intent"}.issubset(frame.columns): raise SystemExit("CSV needs text,intent columns")
    labels=sorted(frame.intent.astype(str).unique()); mapping={v:i for i,v in enumerate(labels)}
    frame["label"]=frame.intent.map(mapping)
    train_df,val_df=train_test_split(frame,test_size=.2,random_state=42,stratify=frame.label)
    tokenizer=AutoTokenizer.from_pretrained("distilbert-base-uncased")
    def encode(batch): return tokenizer(batch["text"],truncation=True,padding="max_length",max_length=96)
    train=Dataset.from_pandas(train_df[["text","label"]]).map(encode,batched=True)
    valid=Dataset.from_pandas(val_df[["text","label"]]).map(encode,batched=True)
    model=AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased",num_labels=len(labels))
    config=LoraConfig(task_type=TaskType.SEQ_CLS,r=args.rank,lora_alpha=16,lora_dropout=.1,
                      target_modules=["q_lin","v_lin"])
    model=get_peft_model(model,config)
    training=TrainingArguments(output_dir=args.output,evaluation_strategy="epoch",
        save_strategy="epoch",num_train_epochs=3,per_device_train_batch_size=16,
        per_device_eval_batch_size=16,report_to="none")
    Trainer(model=model,args=training,train_dataset=train,eval_dataset=valid,tokenizer=tokenizer).train()
    Path(args.output).mkdir(parents=True,exist_ok=True)
    tokenizer.save_pretrained(args.output); model.save_pretrained(args.output)
    Path(args.output,"labels.json").write_text(json.dumps(mapping,indent=2))
if __name__=="__main__": main()
