<template>
  <v-card class="mb-4">
    <v-card-title>Upload Answer Sheet</v-card-title>
    <v-card-text>
      <v-file-input
        label="Answer Sheet Image"
        accept="image/*"
        v-model="file"
        @change="upload"
        prepend-icon="mdi-upload"
      />
      <div v-if="ocrText">
        <h3>Extracted Asnwer Text</h3>
        <pre style="white-space: pre-wrap; background: #f5f5f5; padding: 10px; border-radius: 4px;">{{ ocrText }}</pre>
      </div>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { ref } from 'vue'
const emit = defineEmits(['result'])
const file = ref(null)
const ocrText = ref('')

async function upload() {
  if (!file.value) return
  const formData = new FormData()
  formData.append('files', file.value)
  const res = await fetch('http://localhost:8000/upload-answer-sheets', {
    method: 'POST',
    body: formData
  })
  const data = await res.json()
  // Only emit the first result (since only one file is uploaded)
  ocrText.value = data[0]?.ocr_text || ''
  emit('result', data[0])
}
</script> 