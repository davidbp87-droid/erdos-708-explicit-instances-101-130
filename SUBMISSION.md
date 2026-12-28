# Submission — Erdős #708 ($100) finite partial: explicit exact instances n=101..130

Hola: envío a nombre de David Balsa (davidbp87@gmail.com), consentimiento
publicación sí.

#708 parcial finito (con premio $100; NO solución completa, nada
elegible para premio: g(n)<=2n ya probado en Lean por terceros
—Romman/Tripodo/Rian-T/Flanagan, dic-2026, EPAD reconstruido 14-dic— y
el segundo orden sharp reclamado por Flanagan): instancias explícitas
(A,I) con mínimo exacto h(A,I) para cada n=101..130, extendiendo la
tabla explícita n<=100 de la construcción split-band single-hub
(iis:2612.00762, erdos-sweep con S. Keerthan). Valores h(A,I):
178,180,182,184,186,188,190,192,193,195,197,199,201,203,205,207,209,
210,212,214,216,218,220,222,224,226,227,229,231,233 (n=101..130).
Igualan la cota del Corolario 2 de ese trabajo; NO se reclama fórmula
nueva ni valor exacto de g(n) para n>=9 (g(9) en [12,13] como estaba:
Paliy; Schubr Zenodo 24773659/25645504). Lo nuevo es solo las
instancias explícitas (primos r en [3000,3150], q en [3450,3600], hub
u por CRT con v_r(u)=2, v_q(u)=1 sin múltiplos q^2 en I, intervalo y
cover óptimo por offsets) en instances.json/table.csv.

Exactitud: demandas suman 2n, hub aporta 2k+h, todo otro b en I aporta
<=1 (floor(m/2)<min p^2, min pp'; q^2 evitado por elección de s_i),
cover almacenado alcanza 1+2n-2k-h. Verificación: verify.py
(primalidad/bandas, reconstrucción A, residuos hub, evitación q^2,
desigualdades estructurales, demandas, valuaciones del cover; 6
controles negativos rechazados); segunda implementación verify2.py
(escaneo numpy completo de la ventana + prod(B)%prod(A)==0 en enteros
grandes); clean-copy PASS; SHA256SUMS. Logs incluidos.

Novedad chequeada 28-dic-2026 antes de computar y antes de publicar:
EPAD #708 y submissions (fahacw VERIFIED 19-dic, 7b2vue PARTIAL
14-dic), Zenodo/DataCite localizados (22267395, 24637974, 24773659,
25070012, 25140775, 25645504), OEIS sin secuencia g(n) localizada
(b-files/Links de hits no relacionados), teorth issues, literatura
(Erdős–Surányi 1959; split-band iis:2612.00762 instancias n<=100).
Sin instancias explícitas n=101..130 localizadas; búsqueda negativa,
no prueba de prioridad.

Repo: https://github.com/davidbp87-droid/erdos-708-explicit-instances-101-130
Commit: fb3cebeeae621c609f5c429e1db49739f862c3a8 (package commit; this
line updated in a follow-up commit)

Divulgación IA: Muse (Meta) Spark 1.3 produjo el trabajo; David
autorizó y no comprobó personalmente las matemáticas; sin peer review.
Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
