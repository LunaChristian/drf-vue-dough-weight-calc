<script setup>
import { ref } from 'vue'

// Variables reactivas para cada input
const pesoPorPizza = ref(null)
const cantidadPizzas = ref(null)

// Estado para loading, resultado y errores
const loading = ref(false)
const resultado = ref(null)
const errores = ref(null)

async function pesoTotal() {

  // Marcamos que estamos cargando
  loading.value = true
  resultado.value = null
  errores.value = null

  // Armado del objeto a enviar al backend
  const payload = {
    peso_por_pizza: Number(pesoPorPizza.value),
    cantidad_pizzas: Number(cantidadPizzas.value)
  }

  try {
    const response = await fetch('http://127.0.0.1:8000/api/v1/peso-total/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    })

    if (response.ok) {
      const data = await response.json()
      resultado.value = data
    } else {
      const errorData = await response.json()
      errores.value = errorData
    }
  } catch (error) {
    errores.value = { detalle: ['Error de conexión con el servidor.'] }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <!-- Parte visual: HTML con “superpoderes” de Vue -->
  <div class="app-container">
    <h1>Calculadora de peso total</h1>
    <p class="descripcion">
      Esta mini herramienta usa la API en Django REST Framework para calcular
      el peso total de la masa.
    </p>

    <div class="panel">

      <div class="campo">
        <label>Peso por pizza:</label>
        <input type="number" min="0" v-model="pesoPorPizza" @input="pesoPorPizza = Math.max(1, pesoPorPizza)" />
      </div>

      <div class="campo">
        <label>Cantidad Pizzas:</label>
        <input type="number" min="0" v-model="cantidadPizzas" @input="cantidadPizzas = Math.max(1, cantidadPizzas)" />
      </div>

      <button class="btn-calcular" @click="pesoTotal" :disabled="loading">
        {{ loading ? 'Calculando...' : 'Calcular' }}
      </button>

      <div v-if="resultado" class="resultado">
        <h3 class="resultado-dato">Peso total: {{ resultado.peso_total_masa.toFixed(3) }} KG</h3>
      </div>

      <div v-if="errores" class="errores">
        <h2>Errores</h2>

        <ul class="lista-errores">
          <li v-for="(mensajes, campo) in errores" :key="campo">
            <strong v-if="campo !== 'non_field_errors' && campo !== 'detalle'">
              {{ campo }}:
            </strong>
            <strong v-else>
              General:
            </strong>

            <span v-if="Array.isArray(mensajes)">
              {{ mensajes.join(' ') }}
            </span>
            <span v-else>
              {{ mensajes }}
            </span>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<style scoped></style>
