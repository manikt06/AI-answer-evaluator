<template>
  <v-card>
    <v-card-title>Evaluation Results</v-card-title>
    <v-card-text>
      <div v-for="student in results" :key="student.student" class="mb-4">
        <h3>{{ student.student }}</h3>
        <v-table>
          <thead>
            <tr>
              <th>Question</th>
              <th>Student Answer</th>
              <th>Semantic Similarity</th>
              <th>Spelling Score</th>
              <th>Grammar Score</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(ans, i) in student.answers" :key="i">
              <td>{{ ans.question }}</td>
              <td>{{ ans.student_answer }}</td>
              <td>{{ ans.semantic_similarity }}%</td>
              <td>{{ ans.spelling_score }}%</td>
              <td>{{ ans.grammar_score }}%</td>
            </tr>
          </tbody>
        </v-table>
      </div>
    </v-card-text>
  </v-card>
</template>

<script setup>
defineProps(['results'])
</script> 