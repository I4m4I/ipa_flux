export MODEL_NAME='autodl-tmp/FLUX.1-dev'
#没有本地路径则使用："black-forest-labs/FLUX.1-dev"
#export DATASET_JSON="metainfo_recaptions.jsonl"
export DATASET_JSON="data/output_all.json"
accelerate launch --mixed_precision="bf16" train_flux_ipa_siglip.py \
  --pretrained_model_name_or_path=$MODEL_NAME \
  --train_data_json=$DATASET_JSON \
  --image_column="image" \
  --caption_column="prompt" \
  --short_caption_column="prompt" \
  --mixed_precision="bf16" \
  --resolution=512 \
  --train_batch_size=2 \
  --gradient_accumulation_steps=4 \
  --gradient_checkpointing \
  --learning_rate=2e-5 \
  --lr_scheduler="constant" \
  --lr_warmup_steps=0 \
  --allow_tf32 \
  --allow_adam_bf16 \
  --output_dir="autodl-tmp/ipadapter-v1" \
  --checkpointing_steps=6000 \
  --max_train_steps=24000 \
  --ip_adapter_path='models/ipadapter-v1/ip_adapter-6000.bin' 