<template>
  <v-card class="mb-4">
    <v-card-title>Upload Answer Sheets</v-card-title>
    <v-card-text>
      <v-file-input
        label="Answer Sheet Images"
        accept="image/*"
        multiple
        v-model="files"
        @change="upload"
        prepend-icon="mdi-upload"
      />
      <div v-if="results.length">
        <div v-for="(res, idx) in results" :key="idx" style="margin-bottom: 1.5em;">
          <h3>{{ res.student }}</h3>
          <h4>Extracted Answer Text</h4>
          <pre style="white-space: pre-wrap; background: #f5f5f5; padding: 10px; border-radius: 4px;">{{ res.ocr_text }}</pre>
        </div>
      </div>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { ref } from 'vue'
const emit = defineEmits(['results'])
const files = ref([])
const results = ref([])

async function upload() {
  if (!files.value.length) return
  const formData = new FormData()
  for (const file of files.value) {
    formData.append('files', file)
  }
  const res = await fetch('http://localhost:8000/upload-answer-sheets', {
    method: 'POST',
    body: formData
  })
  const data = await res.json()
  results.value = data
  emit('results', data)
}
</script> 