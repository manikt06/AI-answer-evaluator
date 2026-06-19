<template>
  <v-card>
    <v-card-title>Evaluation Result</v-card-title>
    <v-card-text>
      <h3>{{ result.student }}</h3>
      <div v-if="result.answers && result.answers.length">
        <v-alert type="success" class="mb-4">
          <strong>Average Overall Score:</strong>
          {{ overallScore }}%
        </v-alert>
        <v-table>
          <thead>
            <tr>
              <th>Semantic Similarity</th>
              <th>Spelling Score</th>
              <th>Grammar Score</th>
              <th>Total Score</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(ans, i) in result.answers" :key="i">
              <td>{{ displayScore(ans.semantic_similarity) }}%</td>
              <td>{{ displayScore(ans.spelling_score) }}%</td>
              <td>{{ displayScore(ans.grammar_score) }}%</td>
              <td>{{ displayScore(ans.overall_score) }}%</td>
            </tr>
          </tbody>
        </v-table>
      </div>
      <div v-else>
        <v-alert type="warning">No answers detected. Please check your answer sheet format.</v-alert>
      </div>
      <pre style="color: #888; font-size: 0.9em; margin-top: 1em;">Debug: {{ JSON.stringify(result.answers, null, 2) }}</pre>
    </v-card-text>
  </v-card>
</template>

<script setup>
const props = defineProps(['result'])
// Compute the average overall_score from all answers
const overallScore = props.result.answers && props.result.answers.length
  ? (props.result.answers.reduce((sum, ans) => sum + (ans.overall_score || 0), 0) / props.result.answers.length).toFixed(2)
  : 'N/A'

function displayScore(val) {
  if (val === undefined || val === null || isNaN(val)) return 'N/A';
  return Number(val).toFixed(2);
}
</script> 