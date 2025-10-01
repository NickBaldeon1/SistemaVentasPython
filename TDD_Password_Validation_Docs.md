# Documentación: Aplicando TDD para Validación de Contraseñas

Este documento describe el proceso de Desarrollo Guiado por Pruebas (TDD) que se siguió para añadir una nueva funcionalidad de validación de fortaleza de contraseñas al `AuthService` del proyecto SistemaVentas.

El objetivo fue crear un nuevo método, `validate_password_strength`, que considera una contraseña como "fuerte" si tiene 8 o más caracteres.

## El Ciclo TDD: Red-Green-Refactor

Seguimos el ciclo canónico de TDD para garantizar que el código estuviera cubierto por pruebas desde su concepción.

---

### Paso 1: RED (Escribir una Prueba que Falla)

**Objetivo:** Definir la funcionalidad deseada escribiendo una prueba antes que el código de la implementación.

1.  **Acción**: Se añadió una nueva prueba en `test_auth.py` para un caso que debería fallar: una contraseña demasiado corta.

    ```python
    # En test_auth.py dentro de la clase TestAuthService
    def test_validate_password_strength_is_false_for_short_password(self):
        """Prueba que la validación de contraseña falla para contraseñas cortas."""
        is_strong = self.auth_service.validate_password_strength("12345")
        self.assertFalse(is_strong)
    ```

2.  **Resultado**: Al ejecutar las pruebas, obtuvimos un `AttributeError`. Esto es correcto, ya que el método `validate_password_strength` aún no existía en la clase `AuthService`. **La prueba estaba en ROJO.**

---

### Paso 2: GREEN (Escribir Código Mínimo para Pasar)

**Objetivo:** Escribir la menor cantidad de código posible para que la prueba que fallaba ahora pase.

1.  **Acción**: Se añadió el método `validate_password_strength` a la clase `AuthService` en `auth.py` con la implementación más simple posible.

    ```python
    # En auth.py dentro de la clase AuthService
    def validate_password_strength(self, password: str) -> bool:
        """Valida la fortaleza de una contraseña."""
        return False
    ```

2.  **Resultado**: Al ejecutar las pruebas de nuevo, todas pasaron. **La prueba estaba en VERDE.**

---

### Paso 3: REFACTOR (Mejorar el Código y las Pruebas)

**Objetivo:** Mejorar la implementación del código y la completitud de las pruebas, manteniendo siempre las pruebas en verde.

1.  **Acción (Añadir prueba - Vuelta a RED)**: La prueba existente solo cubría el caso "infeliz". Para hacer la funcionalidad robusta, añadimos una prueba para el caso "feliz": una contraseña lo suficientemente larga.

    ```python
    # En test_auth.py
    def test_validate_password_strength_is_true_for_long_password(self):
        """Prueba que la validación de contraseña es exitosa para contraseñas largas."""
        is_strong = self.auth_service.validate_password_strength("una_clave_muy_larga")
        self.assertTrue(is_strong)
    ```
    Al ejecutar las pruebas, esta nueva prueba falló (`AssertionError: False is not true`), ya que nuestra implementación simple no era correcta.

2.  **Acción (Implementar lógica final - Vuelta a GREEN)**: Se actualizó el método en `auth.py` con la lógica de negocio real.

    ```python
    # En auth.py, la versión final del método
    def validate_password_strength(self, password: str) -> bool:
        """Valida la fortaleza de una contraseña. Mínimo 8 caracteres."""
        return len(password) >= 8
    ```

3.  **Resultado**: Se ejecutó la suite de pruebas completa por última vez. Todas las pruebas, incluyendo los dos casos para la fortaleza de la contraseña, pasaron con éxito. **El ciclo se completó en VERDE.**

## Conclusión

A través del ciclo TDD, hemos añadido de forma segura la funcionalidad `validate_password_strength`. El resultado es un método robusto, predecible y completamente cubierto por pruebas automatizadas que validan su comportamiento.
