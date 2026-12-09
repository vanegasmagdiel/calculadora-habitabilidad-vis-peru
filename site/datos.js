globalThis.datosVIS = {
  "formato": "resultados-exploratorios-vis",
  "version": 1,
  "estado": "corregida-local",
  "motor": {
    "version": "3.0.4",
    "sha256": "51d3bc9dd8a29e05b9683b34d4e99713c9bc0cbff688983c4433a3fb28e09cef",
    "corteNormativo": "2026-12-06"
  },
  "ficha": {
    "archivo": "fichas/Ejemplos_AB_v3_0_4.json",
    "sha256Entradas": "954476e03f3e166b15e20291e23b60fa9394b3ab21c1ca4bcbc2addbb96ffae4"
  },
  "controles": {
    "periodo": "Año de ocupación del ejercicio",
    "personasHogar": 4,
    "ingresoNetoMensualSoles": 2700,
    "usuariosAmbito": 750,
    "demandaEscolarPlazas": 100
  },
  "resultados": [
    {
      "id": "A",
      "nombre": "A · Dotación rezagada",
      "cambio": "Ficha base",
      "entrada": null,
      "tipo": "hipotetico",
      "indice": 67.02187137,
      "deltaIndice": 0,
      "cobertura": 100,
      "rangoPesos": [
        64.71451822,
        68.98739443
      ],
      "areaUtilPersona": 8.75,
      "ocupantesDormitorio": 2,
      "horasAgua": 16,
      "parquePorUsuario": 2.4,
      "coberturaEscolar": 50,
      "cargaVivienda": 27.40740741,
      "cargaConMovilidad": 36.66666667,
      "costos": {
        "cuota": 530,
        "servicios": 120,
        "mantenimiento": 90,
        "movilidad": 250
      },
      "dimensiones": [
        {
          "id": "esp",
          "nombre": "Espacio y privacidad",
          "peso": 20,
          "puntaje": 74.30555556
        },
        {
          "id": "con",
          "nombre": "Confort y salubridad",
          "peso": 15,
          "puntaje": 69.44444444
        },
        {
          "id": "ser",
          "nombre": "Servicios y operación",
          "peso": 20,
          "puntaje": 72.22222222
        },
        {
          "id": "ter",
          "nombre": "Entorno y equipamientos",
          "peso": 20,
          "puntaje": 57.3315791
        },
        {
          "id": "dig",
          "nombre": "Dignidad y asequibilidad",
          "peso": 15,
          "puntaje": 83.33333333
        },
        {
          "id": "com",
          "nombre": "Comunidad y continuidad",
          "peso": 10,
          "puntaje": 33.33333333
        }
      ],
      "metricas": [
        {
          "id": "area",
          "nombre": "Superficie útil por persona",
          "unidad": "m²/persona",
          "valor": 8.75,
          "puntaje": 72.91666667
        },
        {
          "id": "occ",
          "nombre": "Ocupantes por dormitorio",
          "unidad": "personas/dorm.",
          "valor": 2,
          "puntaje": 100
        },
        {
          "id": "priv",
          "nombre": "Privacidad y funcionalidad",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "temp",
          "nombre": "Horas ocupadas en zona de confort",
          "unidad": "%",
          "valor": 70,
          "puntaje": 77.77777778
        },
        {
          "id": "light",
          "nombre": "Ambientes evaluados con luz diurna suficiente",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "air",
          "nombre": "Ambientes con ventilación verificada",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "noise",
          "nombre": "Ruido, humedad y control ambiental",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waterh",
          "nombre": "Disponibilidad de agua",
          "unidad": "h/día",
          "valor": 16,
          "puntaje": 66.66666667
        },
        {
          "id": "service",
          "nombre": "Confiabilidad y gestión de instalaciones",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waste",
          "nombre": "Manejo seguro de residuos",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "park",
          "nombre": "Parque público operativo por usuario",
          "unidad": "m²/usuario",
          "valor": 2.4,
          "puntaje": 40
        },
        {
          "id": "parkt",
          "nombre": "Tiempo hasta parque de uso público",
          "unidad": "min",
          "valor": 18,
          "puntaje": 55.55555556
        },
        {
          "id": "school",
          "nombre": "Tiempo hasta escuela pertinente",
          "unidad": "min",
          "valor": 22,
          "puntaje": 68.18181818
        },
        {
          "id": "health",
          "nombre": "Tiempo hasta atención primaria",
          "unidad": "min",
          "valor": 28,
          "puntaje": 71.42857143
        },
        {
          "id": "bus",
          "nombre": "Tiempo hasta transporte regular",
          "unidad": "min",
          "valor": 17,
          "puntaje": 58.82352941
        },
        {
          "id": "cap",
          "nombre": "Cobertura del equipamiento crítico",
          "unidad": "%",
          "valor": 50,
          "puntaje": 50
        },
        {
          "id": "burden",
          "nombre": "Carga de vivienda y servicios",
          "unidad": "% ingreso",
          "valor": 27.40740741,
          "puntaje": 100
        },
        {
          "id": "tenure",
          "nombre": "Seguridad de tenencia",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "culture",
          "nombre": "Accesibilidad y pertinencia familiar",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "shared",
          "nombre": "Espacio colectivo usable e inclusivo",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "voice",
          "nombre": "Participación y acuerdos",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "upkeep",
          "nombre": "Gestión y mantenimiento barrial",
          "unidad": "",
          "valor": 0,
          "puntaje": 0
        }
      ]
    },
    {
      "id": "B",
      "nombre": "B · Dotación operativa",
      "cambio": "Cambios simultáneos de la ficha B",
      "entrada": null,
      "tipo": "hipotetico",
      "indice": 96.97222222,
      "deltaIndice": 29.95035085,
      "cobertura": 100,
      "rangoPesos": [
        96.32275132,
        97.55991285
      ],
      "areaUtilPersona": 10.75,
      "ocupantesDormitorio": 1.33333333,
      "horasAgua": 24,
      "parquePorUsuario": 6,
      "coberturaEscolar": 95,
      "cargaVivienda": 29.74074074,
      "cargaConMovilidad": 35.11111111,
      "costos": {
        "cuota": 590,
        "servicios": 118,
        "mantenimiento": 95,
        "movilidad": 145
      },
      "dimensiones": [
        {
          "id": "esp",
          "nombre": "Espacio y privacidad",
          "peso": 20,
          "puntaje": 96.52777778
        },
        {
          "id": "con",
          "nombre": "Confort y salubridad",
          "peso": 15,
          "puntaje": 96.66666667
        },
        {
          "id": "ser",
          "nombre": "Servicios y operación",
          "peso": 20,
          "puntaje": 100
        },
        {
          "id": "ter",
          "nombre": "Entorno y equipamientos",
          "peso": 20,
          "puntaje": 99.16666667
        },
        {
          "id": "dig",
          "nombre": "Dignidad y asequibilidad",
          "peso": 15,
          "puntaje": 100
        },
        {
          "id": "com",
          "nombre": "Comunidad y continuidad",
          "peso": 10,
          "puntaje": 83.33333333
        }
      ],
      "metricas": [
        {
          "id": "area",
          "nombre": "Superficie útil por persona",
          "unidad": "m²/persona",
          "valor": 10.75,
          "puntaje": 89.58333333
        },
        {
          "id": "occ",
          "nombre": "Ocupantes por dormitorio",
          "unidad": "personas/dorm.",
          "valor": 1.33333333,
          "puntaje": 100
        },
        {
          "id": "priv",
          "nombre": "Privacidad y funcionalidad",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "temp",
          "nombre": "Horas ocupadas en zona de confort",
          "unidad": "%",
          "valor": 87,
          "puntaje": 96.66666667
        },
        {
          "id": "light",
          "nombre": "Ambientes evaluados con luz diurna suficiente",
          "unidad": "%",
          "valor": 90,
          "puntaje": 90
        },
        {
          "id": "air",
          "nombre": "Ambientes con ventilación verificada",
          "unidad": "%",
          "valor": 100,
          "puntaje": 100
        },
        {
          "id": "noise",
          "nombre": "Ruido, humedad y control ambiental",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "waterh",
          "nombre": "Disponibilidad de agua",
          "unidad": "h/día",
          "valor": 24,
          "puntaje": 100
        },
        {
          "id": "service",
          "nombre": "Confiabilidad y gestión de instalaciones",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "waste",
          "nombre": "Manejo seguro de residuos",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "park",
          "nombre": "Parque público operativo por usuario",
          "unidad": "m²/usuario",
          "valor": 6,
          "puntaje": 100
        },
        {
          "id": "parkt",
          "nombre": "Tiempo hasta parque de uso público",
          "unidad": "min",
          "valor": 9,
          "puntaje": 100
        },
        {
          "id": "school",
          "nombre": "Tiempo hasta escuela pertinente",
          "unidad": "min",
          "valor": 14,
          "puntaje": 100
        },
        {
          "id": "health",
          "nombre": "Tiempo hasta atención primaria",
          "unidad": "min",
          "valor": 20,
          "puntaje": 100
        },
        {
          "id": "bus",
          "nombre": "Tiempo hasta transporte regular",
          "unidad": "min",
          "valor": 9,
          "puntaje": 100
        },
        {
          "id": "cap",
          "nombre": "Cobertura del equipamiento crítico",
          "unidad": "%",
          "valor": 95,
          "puntaje": 95
        },
        {
          "id": "burden",
          "nombre": "Carga de vivienda y servicios",
          "unidad": "% ingreso",
          "valor": 29.74074074,
          "puntaje": 100
        },
        {
          "id": "tenure",
          "nombre": "Seguridad de tenencia",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "culture",
          "nombre": "Accesibilidad y pertinencia familiar",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "shared",
          "nombre": "Espacio colectivo usable e inclusivo",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "voice",
          "nombre": "Participación y acuerdos",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "upkeep",
          "nombre": "Gestión y mantenimiento barrial",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        }
      ]
    },
    {
      "id": "A-parque",
      "nombre": "A con parque operativo de B",
      "cambio": "Parque operativo",
      "entrada": {
        "campo": "parkArea",
        "unidad": "m² de parque operativo",
        "antes": 1800,
        "despues": 4500
      },
      "tipo": "hipotetico",
      "indice": 69.02187137,
      "deltaIndice": 2,
      "cobertura": 100,
      "rangoPesos": [
        67.32241718,
        70.52913659
      ],
      "areaUtilPersona": 8.75,
      "ocupantesDormitorio": 2,
      "horasAgua": 16,
      "parquePorUsuario": 6,
      "coberturaEscolar": 50,
      "cargaVivienda": 27.40740741,
      "cargaConMovilidad": 36.66666667,
      "costos": {
        "cuota": 530,
        "servicios": 120,
        "mantenimiento": 90,
        "movilidad": 250
      },
      "dimensiones": [
        {
          "id": "esp",
          "nombre": "Espacio y privacidad",
          "peso": 20,
          "puntaje": 74.30555556
        },
        {
          "id": "con",
          "nombre": "Confort y salubridad",
          "peso": 15,
          "puntaje": 69.44444444
        },
        {
          "id": "ser",
          "nombre": "Servicios y operación",
          "peso": 20,
          "puntaje": 72.22222222
        },
        {
          "id": "ter",
          "nombre": "Entorno y equipamientos",
          "peso": 20,
          "puntaje": 67.3315791
        },
        {
          "id": "dig",
          "nombre": "Dignidad y asequibilidad",
          "peso": 15,
          "puntaje": 83.33333333
        },
        {
          "id": "com",
          "nombre": "Comunidad y continuidad",
          "peso": 10,
          "puntaje": 33.33333333
        }
      ],
      "metricas": [
        {
          "id": "area",
          "nombre": "Superficie útil por persona",
          "unidad": "m²/persona",
          "valor": 8.75,
          "puntaje": 72.91666667
        },
        {
          "id": "occ",
          "nombre": "Ocupantes por dormitorio",
          "unidad": "personas/dorm.",
          "valor": 2,
          "puntaje": 100
        },
        {
          "id": "priv",
          "nombre": "Privacidad y funcionalidad",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "temp",
          "nombre": "Horas ocupadas en zona de confort",
          "unidad": "%",
          "valor": 70,
          "puntaje": 77.77777778
        },
        {
          "id": "light",
          "nombre": "Ambientes evaluados con luz diurna suficiente",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "air",
          "nombre": "Ambientes con ventilación verificada",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "noise",
          "nombre": "Ruido, humedad y control ambiental",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waterh",
          "nombre": "Disponibilidad de agua",
          "unidad": "h/día",
          "valor": 16,
          "puntaje": 66.66666667
        },
        {
          "id": "service",
          "nombre": "Confiabilidad y gestión de instalaciones",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waste",
          "nombre": "Manejo seguro de residuos",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "park",
          "nombre": "Parque público operativo por usuario",
          "unidad": "m²/usuario",
          "valor": 6,
          "puntaje": 100
        },
        {
          "id": "parkt",
          "nombre": "Tiempo hasta parque de uso público",
          "unidad": "min",
          "valor": 18,
          "puntaje": 55.55555556
        },
        {
          "id": "school",
          "nombre": "Tiempo hasta escuela pertinente",
          "unidad": "min",
          "valor": 22,
          "puntaje": 68.18181818
        },
        {
          "id": "health",
          "nombre": "Tiempo hasta atención primaria",
          "unidad": "min",
          "valor": 28,
          "puntaje": 71.42857143
        },
        {
          "id": "bus",
          "nombre": "Tiempo hasta transporte regular",
          "unidad": "min",
          "valor": 17,
          "puntaje": 58.82352941
        },
        {
          "id": "cap",
          "nombre": "Cobertura del equipamiento crítico",
          "unidad": "%",
          "valor": 50,
          "puntaje": 50
        },
        {
          "id": "burden",
          "nombre": "Carga de vivienda y servicios",
          "unidad": "% ingreso",
          "valor": 27.40740741,
          "puntaje": 100
        },
        {
          "id": "tenure",
          "nombre": "Seguridad de tenencia",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "culture",
          "nombre": "Accesibilidad y pertinencia familiar",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "shared",
          "nombre": "Espacio colectivo usable e inclusivo",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "voice",
          "nombre": "Participación y acuerdos",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "upkeep",
          "nombre": "Gestión y mantenimiento barrial",
          "unidad": "",
          "valor": 0,
          "puntaje": 0
        }
      ]
    },
    {
      "id": "A-plazas",
      "nombre": "A con plazas escolares de B",
      "cambio": "Plazas escolares",
      "entrada": {
        "campo": "places",
        "unidad": "plazas disponibles",
        "antes": 50,
        "despues": 95
      },
      "tipo": "hipotetico",
      "indice": 68.52187137,
      "deltaIndice": 1.5,
      "cobertura": 100,
      "rangoPesos": [
        66.67103996,
        70.13697973
      ],
      "areaUtilPersona": 8.75,
      "ocupantesDormitorio": 2,
      "horasAgua": 16,
      "parquePorUsuario": 2.4,
      "coberturaEscolar": 95,
      "cargaVivienda": 27.40740741,
      "cargaConMovilidad": 36.66666667,
      "costos": {
        "cuota": 530,
        "servicios": 120,
        "mantenimiento": 90,
        "movilidad": 250
      },
      "dimensiones": [
        {
          "id": "esp",
          "nombre": "Espacio y privacidad",
          "peso": 20,
          "puntaje": 74.30555556
        },
        {
          "id": "con",
          "nombre": "Confort y salubridad",
          "peso": 15,
          "puntaje": 69.44444444
        },
        {
          "id": "ser",
          "nombre": "Servicios y operación",
          "peso": 20,
          "puntaje": 72.22222222
        },
        {
          "id": "ter",
          "nombre": "Entorno y equipamientos",
          "peso": 20,
          "puntaje": 64.8315791
        },
        {
          "id": "dig",
          "nombre": "Dignidad y asequibilidad",
          "peso": 15,
          "puntaje": 83.33333333
        },
        {
          "id": "com",
          "nombre": "Comunidad y continuidad",
          "peso": 10,
          "puntaje": 33.33333333
        }
      ],
      "metricas": [
        {
          "id": "area",
          "nombre": "Superficie útil por persona",
          "unidad": "m²/persona",
          "valor": 8.75,
          "puntaje": 72.91666667
        },
        {
          "id": "occ",
          "nombre": "Ocupantes por dormitorio",
          "unidad": "personas/dorm.",
          "valor": 2,
          "puntaje": 100
        },
        {
          "id": "priv",
          "nombre": "Privacidad y funcionalidad",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "temp",
          "nombre": "Horas ocupadas en zona de confort",
          "unidad": "%",
          "valor": 70,
          "puntaje": 77.77777778
        },
        {
          "id": "light",
          "nombre": "Ambientes evaluados con luz diurna suficiente",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "air",
          "nombre": "Ambientes con ventilación verificada",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "noise",
          "nombre": "Ruido, humedad y control ambiental",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waterh",
          "nombre": "Disponibilidad de agua",
          "unidad": "h/día",
          "valor": 16,
          "puntaje": 66.66666667
        },
        {
          "id": "service",
          "nombre": "Confiabilidad y gestión de instalaciones",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waste",
          "nombre": "Manejo seguro de residuos",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "park",
          "nombre": "Parque público operativo por usuario",
          "unidad": "m²/usuario",
          "valor": 2.4,
          "puntaje": 40
        },
        {
          "id": "parkt",
          "nombre": "Tiempo hasta parque de uso público",
          "unidad": "min",
          "valor": 18,
          "puntaje": 55.55555556
        },
        {
          "id": "school",
          "nombre": "Tiempo hasta escuela pertinente",
          "unidad": "min",
          "valor": 22,
          "puntaje": 68.18181818
        },
        {
          "id": "health",
          "nombre": "Tiempo hasta atención primaria",
          "unidad": "min",
          "valor": 28,
          "puntaje": 71.42857143
        },
        {
          "id": "bus",
          "nombre": "Tiempo hasta transporte regular",
          "unidad": "min",
          "valor": 17,
          "puntaje": 58.82352941
        },
        {
          "id": "cap",
          "nombre": "Cobertura del equipamiento crítico",
          "unidad": "%",
          "valor": 95,
          "puntaje": 95
        },
        {
          "id": "burden",
          "nombre": "Carga de vivienda y servicios",
          "unidad": "% ingreso",
          "valor": 27.40740741,
          "puntaje": 100
        },
        {
          "id": "tenure",
          "nombre": "Seguridad de tenencia",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "culture",
          "nombre": "Accesibilidad y pertinencia familiar",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "shared",
          "nombre": "Espacio colectivo usable e inclusivo",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "voice",
          "nombre": "Participación y acuerdos",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "upkeep",
          "nombre": "Gestión y mantenimiento barrial",
          "unidad": "",
          "valor": 0,
          "puntaje": 0
        }
      ]
    },
    {
      "id": "A-agua",
      "nombre": "A con horas de agua de B",
      "cambio": "Horas de agua",
      "entrada": {
        "campo": "waterh",
        "unidad": "h/día de agua",
        "antes": 16,
        "despues": 24
      },
      "tipo": "hipotetico",
      "indice": 69.2440936,
      "deltaIndice": 2.22222222,
      "cobertura": 100,
      "rangoPesos": [
        66.64688537,
        71.57488822
      ],
      "areaUtilPersona": 8.75,
      "ocupantesDormitorio": 2,
      "horasAgua": 24,
      "parquePorUsuario": 2.4,
      "coberturaEscolar": 50,
      "cargaVivienda": 27.40740741,
      "cargaConMovilidad": 36.66666667,
      "costos": {
        "cuota": 530,
        "servicios": 120,
        "mantenimiento": 90,
        "movilidad": 250
      },
      "dimensiones": [
        {
          "id": "esp",
          "nombre": "Espacio y privacidad",
          "peso": 20,
          "puntaje": 74.30555556
        },
        {
          "id": "con",
          "nombre": "Confort y salubridad",
          "peso": 15,
          "puntaje": 69.44444444
        },
        {
          "id": "ser",
          "nombre": "Servicios y operación",
          "peso": 20,
          "puntaje": 83.33333333
        },
        {
          "id": "ter",
          "nombre": "Entorno y equipamientos",
          "peso": 20,
          "puntaje": 57.3315791
        },
        {
          "id": "dig",
          "nombre": "Dignidad y asequibilidad",
          "peso": 15,
          "puntaje": 83.33333333
        },
        {
          "id": "com",
          "nombre": "Comunidad y continuidad",
          "peso": 10,
          "puntaje": 33.33333333
        }
      ],
      "metricas": [
        {
          "id": "area",
          "nombre": "Superficie útil por persona",
          "unidad": "m²/persona",
          "valor": 8.75,
          "puntaje": 72.91666667
        },
        {
          "id": "occ",
          "nombre": "Ocupantes por dormitorio",
          "unidad": "personas/dorm.",
          "valor": 2,
          "puntaje": 100
        },
        {
          "id": "priv",
          "nombre": "Privacidad y funcionalidad",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "temp",
          "nombre": "Horas ocupadas en zona de confort",
          "unidad": "%",
          "valor": 70,
          "puntaje": 77.77777778
        },
        {
          "id": "light",
          "nombre": "Ambientes evaluados con luz diurna suficiente",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "air",
          "nombre": "Ambientes con ventilación verificada",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "noise",
          "nombre": "Ruido, humedad y control ambiental",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waterh",
          "nombre": "Disponibilidad de agua",
          "unidad": "h/día",
          "valor": 24,
          "puntaje": 100
        },
        {
          "id": "service",
          "nombre": "Confiabilidad y gestión de instalaciones",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waste",
          "nombre": "Manejo seguro de residuos",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "park",
          "nombre": "Parque público operativo por usuario",
          "unidad": "m²/usuario",
          "valor": 2.4,
          "puntaje": 40
        },
        {
          "id": "parkt",
          "nombre": "Tiempo hasta parque de uso público",
          "unidad": "min",
          "valor": 18,
          "puntaje": 55.55555556
        },
        {
          "id": "school",
          "nombre": "Tiempo hasta escuela pertinente",
          "unidad": "min",
          "valor": 22,
          "puntaje": 68.18181818
        },
        {
          "id": "health",
          "nombre": "Tiempo hasta atención primaria",
          "unidad": "min",
          "valor": 28,
          "puntaje": 71.42857143
        },
        {
          "id": "bus",
          "nombre": "Tiempo hasta transporte regular",
          "unidad": "min",
          "valor": 17,
          "puntaje": 58.82352941
        },
        {
          "id": "cap",
          "nombre": "Cobertura del equipamiento crítico",
          "unidad": "%",
          "valor": 50,
          "puntaje": 50
        },
        {
          "id": "burden",
          "nombre": "Carga de vivienda y servicios",
          "unidad": "% ingreso",
          "valor": 27.40740741,
          "puntaje": 100
        },
        {
          "id": "tenure",
          "nombre": "Seguridad de tenencia",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "culture",
          "nombre": "Accesibilidad y pertinencia familiar",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "shared",
          "nombre": "Espacio colectivo usable e inclusivo",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "voice",
          "nombre": "Participación y acuerdos",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "upkeep",
          "nombre": "Gestión y mantenimiento barrial",
          "unidad": "",
          "valor": 0,
          "puntaje": 0
        }
      ]
    },
    {
      "id": "A-movilidad",
      "nombre": "A con gasto de movilidad de B",
      "cambio": "Gasto de movilidad",
      "entrada": {
        "campo": "mob",
        "unidad": "S/ al mes de movilidad",
        "antes": 250,
        "despues": 145
      },
      "tipo": "hipotetico",
      "indice": 67.02187137,
      "deltaIndice": 0,
      "cobertura": 100,
      "rangoPesos": [
        64.71451822,
        68.98739443
      ],
      "areaUtilPersona": 8.75,
      "ocupantesDormitorio": 2,
      "horasAgua": 16,
      "parquePorUsuario": 2.4,
      "coberturaEscolar": 50,
      "cargaVivienda": 27.40740741,
      "cargaConMovilidad": 32.77777778,
      "costos": {
        "cuota": 530,
        "servicios": 120,
        "mantenimiento": 90,
        "movilidad": 145
      },
      "dimensiones": [
        {
          "id": "esp",
          "nombre": "Espacio y privacidad",
          "peso": 20,
          "puntaje": 74.30555556
        },
        {
          "id": "con",
          "nombre": "Confort y salubridad",
          "peso": 15,
          "puntaje": 69.44444444
        },
        {
          "id": "ser",
          "nombre": "Servicios y operación",
          "peso": 20,
          "puntaje": 72.22222222
        },
        {
          "id": "ter",
          "nombre": "Entorno y equipamientos",
          "peso": 20,
          "puntaje": 57.3315791
        },
        {
          "id": "dig",
          "nombre": "Dignidad y asequibilidad",
          "peso": 15,
          "puntaje": 83.33333333
        },
        {
          "id": "com",
          "nombre": "Comunidad y continuidad",
          "peso": 10,
          "puntaje": 33.33333333
        }
      ],
      "metricas": [
        {
          "id": "area",
          "nombre": "Superficie útil por persona",
          "unidad": "m²/persona",
          "valor": 8.75,
          "puntaje": 72.91666667
        },
        {
          "id": "occ",
          "nombre": "Ocupantes por dormitorio",
          "unidad": "personas/dorm.",
          "valor": 2,
          "puntaje": 100
        },
        {
          "id": "priv",
          "nombre": "Privacidad y funcionalidad",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "temp",
          "nombre": "Horas ocupadas en zona de confort",
          "unidad": "%",
          "valor": 70,
          "puntaje": 77.77777778
        },
        {
          "id": "light",
          "nombre": "Ambientes evaluados con luz diurna suficiente",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "air",
          "nombre": "Ambientes con ventilación verificada",
          "unidad": "%",
          "valor": 75,
          "puntaje": 75
        },
        {
          "id": "noise",
          "nombre": "Ruido, humedad y control ambiental",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waterh",
          "nombre": "Disponibilidad de agua",
          "unidad": "h/día",
          "valor": 16,
          "puntaje": 66.66666667
        },
        {
          "id": "service",
          "nombre": "Confiabilidad y gestión de instalaciones",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "waste",
          "nombre": "Manejo seguro de residuos",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "park",
          "nombre": "Parque público operativo por usuario",
          "unidad": "m²/usuario",
          "valor": 2.4,
          "puntaje": 40
        },
        {
          "id": "parkt",
          "nombre": "Tiempo hasta parque de uso público",
          "unidad": "min",
          "valor": 18,
          "puntaje": 55.55555556
        },
        {
          "id": "school",
          "nombre": "Tiempo hasta escuela pertinente",
          "unidad": "min",
          "valor": 22,
          "puntaje": 68.18181818
        },
        {
          "id": "health",
          "nombre": "Tiempo hasta atención primaria",
          "unidad": "min",
          "valor": 28,
          "puntaje": 71.42857143
        },
        {
          "id": "bus",
          "nombre": "Tiempo hasta transporte regular",
          "unidad": "min",
          "valor": 17,
          "puntaje": 58.82352941
        },
        {
          "id": "cap",
          "nombre": "Cobertura del equipamiento crítico",
          "unidad": "%",
          "valor": 50,
          "puntaje": 50
        },
        {
          "id": "burden",
          "nombre": "Carga de vivienda y servicios",
          "unidad": "% ingreso",
          "valor": 27.40740741,
          "puntaje": 100
        },
        {
          "id": "tenure",
          "nombre": "Seguridad de tenencia",
          "unidad": "",
          "valor": 1,
          "puntaje": 100
        },
        {
          "id": "culture",
          "nombre": "Accesibilidad y pertinencia familiar",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "shared",
          "nombre": "Espacio colectivo usable e inclusivo",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "voice",
          "nombre": "Participación y acuerdos",
          "unidad": "",
          "valor": 0.5,
          "puntaje": 50
        },
        {
          "id": "upkeep",
          "nombre": "Gestión y mantenimiento barrial",
          "unidad": "",
          "valor": 0,
          "puntaje": 0
        }
      ]
    }
  ]
};
