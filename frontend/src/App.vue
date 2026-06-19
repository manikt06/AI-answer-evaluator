<script setup>
import { ref } from 'vue'
import QuestionSheetUploader from './components/QuestionSheetUploader.vue'
import AnswerSheetsUploader from './components/AnswerSheetsUploader.vue'
import ResultTable from './components/ResultTable.vue'

const step = ref(1)
const questions = ref([])
const result = ref(null)
const results = ref([])

function onQuestionsExtracted(qas) {
  questions.value = qas.questions
  step.value = 2
}

function onResults(resArr) {
  results.value = resArr
  step.value = 3
}
</script>

<template>
  <v-app>
    <v-main>
      <v-container>
        <h1>AI Answer Sheet Evaluator</h1>
        <QuestionSheetUploader v-if="step === 1" @questionsExtracted="onQuestionsExtracted" />
        <AnswerSheetsUploader
          v-if="step === 2"
          :questions="questions"
          @results="onResults"
        />
        <div v-if="step === 3">
          <div v-for="(res, idx) in results" :key="idx" style="margin-bottom: 2em;">
            <h2>{{ res.student }}</h2>
            <h4>Answer Text</h4>
            <pre style="white-space: pre-wrap; background: #f5f5f5; padding: 10px; border-radius: 4px;">{{ res.ocr_text }}</pre>
            <ResultTable :result="res" />
          </div>
        </div>
      </v-container>
    </v-main>
  </v-app>
</template>

<style scoped>
.logo {
  height: 6em;
  padding: 1.5em;
  will-change: filter;
  transition: filter 300ms;
}
.logo:hover {
  filter: drop-shadow(0 0 2em #646cffaa);
}
.logo.vue:hover {
  filter: drop-shadow(0 0 2em #42b883aa);
}
</style>
