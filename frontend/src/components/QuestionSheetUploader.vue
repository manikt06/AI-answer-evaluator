<template>
  <v-card class="mb-4">
    <v-card-title>Upload Model Answer Sheet</v-card-title>
    <v-card-text>
      <div v-if="ocrText">
        <h3>Extracted Question Text</h3>
        <pre style="white-space: pre-wrap; background: #f5f5f5; padding: 10px; border-radius: 4px;">{{ ocrText }}</pre>
      </div>
      <v-file-input
        label="Model Answer"
        accept="image/*"
        v-model="file"
        @change="upload"
        prepend-icon="mdi-upload"
      />
      <div v-if="questions.length">
        <h3>Extracted Questions</h3>
        <ul>
          <li v-for="(q, i) in questions" :key="i">{{ q }}</li>
        </ul>
      </div>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { ref } from 'vue'
const emit = defineEmits(['questionsExtracted'])
const file = ref(null)
const questions = ref([])
const ocrText = ref('')

async function upload() {
  if (!file.value) return
  const formData = new FormData()
  formData.append('file', file.value)
  const res = await fetch('http://localhost:8000/upload-question-sheet', {
    method: 'POST',
    body: formData
  })
  const data = await res.json()
  questions.value = data.questions
  ocrText.value = data.ocr_text
  emit('questionsExtracted', data)
}
</script> 