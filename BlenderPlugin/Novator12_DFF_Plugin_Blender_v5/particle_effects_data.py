# particle_effects_data.py

PARTICLE_EFFECT_LUT = {
    "smoke10": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 75,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 75,
                        "Force": {
                            "x": 50.71419,
                            "y": -5.2453665E-06,
                            "z": -108.756935
                        },
                        "EmitterPosition": {"x": 0, "y": 0, "z": 0},
                        "EmitterSize": {"x": 0.5, "y": 0.5, "z": 0.5},
                        "TimeBetweenEmissions": 0.5,
                        "TimeBetweenEmissionsRandom": 0.33333334,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 200,
                        "InitialVelocityRandom": 100,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {"x": 0, "y": 0, "z": 32},
                        "InitialDirectionRandom": {"x": 2, "y": 2, "z": 0.02},
                        "ParticleSize": {"x": 1, "y": 1},
                        "Color": {"red": 128, "green": 255, "blue": 255, "alpha": 255},
                        "TextureCoordinates": [
                            {"x": 0, "y": 0},
                            {"x": 1, "y": 1},
                            {"x": 1.33e-42, "y": 1.309e-42},
                            {"x": 1.345e-42, "y": 1.28e-42}
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {"red": 38, "green": 38, "blue": 38, "alpha": 127.5},
                        "StartColorRandom": {"red": 0, "green": 0, "blue": 0, "alpha": 0},
                        "EndColor": {"red": 69, "green": 69, "blue": 69, "alpha": 25.5},
                        "EndColorRandom": {"red": 0, "green": 0, "blue": 0, "alpha": 0}
                    },
                    "TextureCoordinates": {
                        "StartUV0": {"x": 0, "y": 0},
                        "StartUV0Random": {"x": 0, "y": 0},
                        "EndUV0": {"x": 0.90000004, "y": 0},
                        "EndUV0Random": {"x": 0, "y": 0},
                        "StartUV1": {"x": 0.1, "y": 1},
                        "StartUV1Random": {"x": 0, "y": 0},
                        "EndUV1": {"x": 1, "y": 1},
                        "EndUV1Random": {"x": 0, "y": 0}
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {"x": 50, "y": 50},
                        "StartSizeRandom": {"x": 0, "y": 0},
                        "EndSize": {"x": 300, "y": 600},
                        "EndSizeRandom": {"x": 200, "y": 400}
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {"red": 38, "green": 38, "blue": 38, "alpha": 127.5},
                                "MidColorBias": {"red": 2, "green": 2, "blue": 2, "alpha": 0}
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {"red": 38, "green": 38, "blue": 38, "alpha": 127.5},
                                "MidColorBias": {"red": 0, "green": 0, "blue": 0, "alpha": 0}
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {"red": 55.000004, "green": 55.000004, "blue": 55.000004, "alpha": 51},
                                "MidColorBias": {"red": 0, "green": 0, "blue": 0, "alpha": 0}
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {"x": 150, "y": 200},
                                "MidSizeBias": {"x": 100, "y": 140}
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {"x": 200, "y": 300},
                                "MidSizeBias": {"x": 100, "y": 400}
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {"x": 200, "y": 500},
                                "MidSizeBias": {"x": 200, "y": 400}
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.1, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.2, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.2, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.3, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.3, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.4, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.4, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.5, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.5, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.6, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.6, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.7, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.7, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.8, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {"u": 0.8, "v": 0},
                                "MidUV0Bias": {"u": 0, "v": 0},
                                "MidUV1": {"u": 0.90000004, "v": 1},
                                "MidUV1Bias": {"u": 0, "v": 0}
                            }
                        ]
                    }
                }
            ]
        }
    },
    "fire02": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 59536,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 48,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 48,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 0,
                        "ParticleLife": 0.8333334,
                        "ParticleLifeRandom": 0,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 80,
                            "y": 130
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 9.642894e-39,
                                "y": 9.183704e-39
                            },
                            {
                                "x": 1.0102052e-38,
                                "y": 1.44e-43
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "fire02",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 250.00002,
                            "green": 250.00002,
                            "blue": 250.00002,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 250.00002,
                            "green": 250.00002,
                            "blue": 250.00002,
                            "alpha": 255
                        },
                        "EndColorRandom": {
                            "red": 2,
                            "green": 2,
                            "blue": 2,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.91999996,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.04,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 0.96,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": -20,
                        "StartRotateRandom": 0,
                        "EndRotate": -20,
                        "EndRotateRandom": 0
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": {
                        "UseDirection": False,
                        "Random": False,
                        "PointList": [
                            {
                                "x": -1.6972677e-05,
                                "y": -2.2382583e-05,
                                "z": -2.8980601e-05
                            },
                            {
                                "x": 70.45405,
                                "y": 559.3705,
                                "z": 1319.3811
                            },
                            {
                                "x": 40.193428,
                                "y": 1108.8148,
                                "z": 1283.1187
                            },
                            {
                                "x": 11.097094,
                                "y": 753.883,
                                "z": 1338.8953
                            },
                            {
                                "x": 2.5581362,
                                "y": 908.9255,
                                "z": 1328.6627
                            },
                            {
                                "x": -863.7427,
                                "y": 836.85425,
                                "z": 1902.105
                            },
                            {
                                "x": -845.54034,
                                "y": 506.3539,
                                "z": 1923.9176
                            },
                            {
                                "x": -928.0423,
                                "y": 956.68036,
                                "z": 1906.472
                            },
                            {
                                "x": -1317.328,
                                "y": 935.824,
                                "z": 1915.3145
                            },
                            {
                                "x": -881.1258,
                                "y": 810.08435,
                                "z": 2644.3967
                            },
                            {
                                "x": -872.7234,
                                "y": 657.5209,
                                "z": 2654.4656
                            },
                            {
                                "x": -1040.4478,
                                "y": 949.52386,
                                "z": 2638.0938
                            },
                            {
                                "x": -1196.6864,
                                "y": 941.15326,
                                "z": 2641.6426
                            },
                            {
                                "x": -1104.2192,
                                "y": 1735.4486,
                                "z": 2018.3694
                            },
                            {
                                "x": -787.219,
                                "y": 1752.4321,
                                "z": 2011.1688
                            },
                            {
                                "x": -786.7644,
                                "y": 1783.8152,
                                "z": 1418.2747
                            }
                        ],
                        "DirectionList": []
                    },
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.041666668,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.04,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.08,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.083333336,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.08,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.12,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.125,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.12,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.16,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.16666667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.16,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.19999999,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.20833333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.19999999,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.24,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.24,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.28,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.29166666,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.28,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.32,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.33333334,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.32,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.35999998,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.375,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.35999998,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.39999998,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.41666666,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.39999998,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.44,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.45833334,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.44,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.48,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.48,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.52,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5416667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.52,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.56,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5833333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.56,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.59999996,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.625,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.59999996,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.64,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6666667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.64,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.68,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7083333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.68,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.71999997,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.71999997,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.76,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7916667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.76,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.79999995,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8333333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.79999995,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.84,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.875,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.84,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.88,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.9166667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.88,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.91999996,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    "woodchip": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 10304,
                    "EmitterPropsId": 19552,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 600,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 600,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": -300
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 119.2955,
                            "y": 119.2955,
                            "z": 119.2955
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 100,
                        "InitialVelocityRandom": 74.550385,
                        "ParticleLife": 0.6666667,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.1,
                            "y": 0.1,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 10,
                            "y": 7
                        },
                        "ParticleSize_SeriMisstake": 2147483647,
                        "Color": {
                            "red": 127,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.8e-44,
                                "y": 1.5e-44
                            },
                            {
                                "x": 6.6e-44,
                                "y": 2.17e-43
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "woodchip",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": None,
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 90,
                        "EndRotate": 90,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 3.7277482,
                        "RadiusGap": 0.5,
                        "UseSphereEmission": True
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    "PB_Weathermachine_lightning": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 60560,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 41,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 41,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 32.68158,
                            "y": 32.68158,
                            "z": 60.227192
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 13,
                        "NumParticlesPerEmissionRandom": 23,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 0.06666667,
                        "ParticleLifeRandom": 0.13333334,
                        "InitialDirection": {
                            "x": 2.27,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "ParticleSize": {
                            "x": 200,
                            "y": 60
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 4.65e-43,
                                "y": 6.383398e-10
                            },
                            {
                                "x": 6.82e-43,
                                "y": 4.59184e-40
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "PB_Weathermachine_lightning",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 204
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 84,
                            "green": 59.000004,
                            "blue": 211.00002,
                            "alpha": 127.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0,
                            "y": 0.75
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 1,
                            "y": 0.25
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 30,
                        "StartRotateRandom": 30,
                        "EndRotate": 30,
                        "EndRotateRandom": 30
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": {
                        "Radius": 76.25696,
                        "RadiusGap": 0.5,
                        "Height": 60.227192,
                        "UseCircleEmission": False,
                        "DirRotation": 0
                    },
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.25
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.5
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.5
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.75
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    "sulfur_spray": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 30816,
                    "EmitterPropsId": 31856,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 35,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 35,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 72.3574,
                            "y": 36.1787,
                            "z": 2.1707227
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 90,
                        "InitialVelocityRandom": 30,
                        "ParticleLife": 0.93333334,
                        "ParticleLifeRandom": 0.2,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.1,
                            "y": 0.1,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 75,
                            "y": 75
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 0,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "sulfur_spray",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 0,
                        "EndRotate": 0,
                        "EndRotateRandom": 50.000004
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    "salimTrapIcon": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 26704,
                    "EmitterPropsId": 52336,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 1,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 1,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 26.69075,
                            "y": 26.69075,
                            "z": 26.69075
                        },
                        "TimeBetweenEmissions": 2,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 0,
                        "ParticleLife": 1,
                        "ParticleLifeRandom": 0,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.1,
                            "y": 0.1,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 169.29698,
                            "y": 169.29698
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.01e-43,
                                "y": 8.7432e-32
                            },
                            {
                                "x": 1.11e-43,
                                "y": 1.836717e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "salimTrapIcon",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": None,
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 0,
                        "RadiusGap": 0,
                        "UseSphereEmission": False
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    "TMP_resourceGold_Sparkle": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 57472,
                    "EmitterPropsId": 58512,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 5,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 5,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 150,
                            "y": 150,
                            "z": 5
                        },
                        "TimeBetweenEmissions": 0.06666667,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 2,
                        "InitialVelocity": 1,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 0.33333334,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": -1
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.9420925e+31,
                                "y": 1.211889e+25
                            },
                            {
                                "x": 7.7100935e+28,
                                "y": 1.8037311e+28
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "TMP_resourceGold_Sparkle",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 255,
                            "green": 127.5,
                            "blue": 0,
                            "alpha": 255
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 1.36765,
                            "y": 1.36765
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 1.36765,
                            "y": 1.36765
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 360,
                        "EndRotate": 0,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.9,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 13.6765,
                                    "y": 13.6765
                                },
                                "MidSizeBias": {
                                    "x": 13.6765,
                                    "y": 13.6765
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },

    "XD_StoneSparkles": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 57472,
                    "EmitterPropsId": 58512,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 5,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 5,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 111.39,
                            "y": 136.5,
                            "z": 12.736
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 1,
                        "InitialVelocityRandom": 4,
                        "ParticleLife": 0.46666667,
                        "ParticleLifeRandom": 0.033333335,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": -1
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 2e-44,
                                "y": 2e-44
                            },
                            {
                                "x": 2e-44,
                                "y": 2.1e-44
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "XD_StoneSparkles",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 221.00002,
                            "blue": 191,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 216.00002,
                            "green": 142,
                            "blue": 75,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 20,
                            "y": 20
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 1,
                            "y": 1
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 360,
                        "EndRotate": 0,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.9,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 216.00002,
                                    "green": 142,
                                    "blue": 75,
                                    "alpha": 51
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 20,
                                    "y": 20
                                },
                                "MidSizeBias": {
                                    "x": 10,
                                    "y": 10
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },

    "smoke11": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 57472,
                    "EmitterPropsId": 58512,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 147,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 147,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.33333334,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 120.38401,
                        "InitialVelocityRandom": 56.1,
                        "ParticleLife": 7.5333333,
                        "ParticleLifeRandom": 0.23333333,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 8.6324516e-17,
                                "y": 5.51153e-40
                            },
                            {
                                "x": 7.34687e-40,
                                "y": 2.8967556e-35
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke11",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 221.00002,
                            "green": 136,
                            "blue": 102.00001,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 120,
                            "y": 120
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 198.31009,
                            "y": 705.9
                        },
                        "EndSizeRandom": {
                            "x": 22,
                            "y": 21
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 18
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.31,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 223.00002,
                                    "green": 208.00002,
                                    "blue": 188,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.39,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 119.00001,
                                    "green": 119.00001,
                                    "blue": 119.00001,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 133.2473,
                                    "y": 328.02
                                },
                                "MidSizeBias": {
                                    "x": 74,
                                    "y": 25
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    "XF_Leaves": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 12368,
                    "EmitterPropsId": 13408,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 10,
                    "EmitterStandard": {
                        "Seed": 3,
                        "MaxParticles": 10,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 150,
                            "y": 150,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 1,
                        "TimeBetweenEmissionsRandom": 0.93333334,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 60,
                        "InitialVelocityRandom": 40,
                        "ParticleLife": 8,
                        "ParticleLifeRandom": 1.5,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": -1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.1,
                            "y": 0.1,
                            "z": 0.5
                        },
                        "ParticleSize": {
                            "x": 13,
                            "y": 13
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 0.5,
                                "y": 0.5
                            },
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1e-45,
                                "y": 8.5721096e-36
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "XF_Leaves",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 128,
                            "green": 128,
                            "blue": 128,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 128,
                            "green": 128,
                            "blue": 128,
                            "alpha": 255
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 360,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    "smoke12": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 30,
                    "EmitterStandard": {
                        "Seed": 30,
                        "MaxParticles": 30,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 100,
                            "y": 100,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.2,
                        "TimeBetweenEmissionsRandom": 0.1,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 1.582859,
                        "InitialVelocityRandom": 2.7197943,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": -396.79013
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 8.908151e-39,
                                "y": 7.347002e-39
                            },
                            {
                                "x": 1.0285723e-38,
                                "y": 6.704133e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke12",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 148,
                            "green": 114.00001,
                            "blue": 77,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 157,
                            "green": 150,
                            "blue": 124.00001,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 300,
                            "y": 250
                        },
                        "StartSizeRandom": {
                            "x": 30.841,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 400,
                            "y": 268
                        },
                        "EndSizeRandom": {
                            "x": 50,
                            "y": 50
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.65999997,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 242.00002,
                                    "blue": 191,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.41000023,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 350,
                                    "y": 350
                                },
                                "MidSizeBias": {
                                    "x": 40,
                                    "y": 40
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    "fire01": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 20608,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 10,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 10,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 5.45,
                        "InitialVelocityRandom": 0,
                        "ParticleLife": 0.8333334,
                        "ParticleLifeRandom": 0,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 200,
                            "y": 110
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 6.244926e-39,
                                "y": 8.724488e-39
                            },
                            {
                                "x": 4.68371e-39,
                                "y": 7.62248e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "fire01",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 250.00002,
                            "green": 250.00002,
                            "blue": 250.00002,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 250.00002,
                            "green": 250.00002,
                            "blue": 250.00002,
                            "alpha": 255
                        },
                        "EndColorRandom": {
                            "red": 2,
                            "green": 2,
                            "blue": 2,
                            "alpha": 76.5
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.91999996,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.04,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 0.96,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": -60,
                        "StartRotateRandom": 20,
                        "EndRotate": -60,
                        "EndRotateRandom": 20
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.041666668,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.04,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.08,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.083333336,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.08,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.12,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.125,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.12,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.16,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.16666667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.16,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.19999999,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.20833333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.19999999,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.24,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.24,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.28,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.29166666,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.28,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.32,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.33333334,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.32,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.35999998,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.375,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.35999998,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.39999998,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.41666666,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.39999998,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.44,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.45833334,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.44,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.48,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.48,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.52,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5416667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.52,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.56,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5833333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.56,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.59999996,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.625,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.59999996,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.64,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6666667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.64,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.68,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7083333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.68,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.71999997,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.71999997,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.76,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7916667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.76,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.79999995,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8333333,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.79999995,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.84,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.875,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.84,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.88,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.9166667,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.88,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.91999996,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    "firewheel": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 12368,
                    "EmitterPropsId": 21616,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 200,
                    "EmitterStandard": {
                        "Seed": 2,
                        "MaxParticles": 200,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 4.378521,
                            "y": 4.378521,
                            "z": 1.6235573
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 0.67441154,
                        "InitialVelocityRandom": 1.3488231,
                        "ParticleLife": 1.3333334,
                        "ParticleLifeRandom": 1.3333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.1348823
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 63.71852,
                            "y": 63.71853
                        },
                        "ParticleSize_SeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 6.0264154e-30,
                                "y": 1.285705e-39
                            },
                            {
                                "x": 7.35047e-40,
                                "y": 6.5549e-34
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "firewheel",
                            "textureAlpha": "",
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 251.00002,
                            "green": 252.00002,
                            "blue": 198.00002,
                            "alpha": 76.5
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 251.00002,
                            "green": 252.00002,
                            "blue": 198.00002,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 0,
                        "EndRotate": 3600.0002,
                        "EndRotateRandom": 300
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 10.946303,
                        "RadiusGap": 0,
                        "UseSphereEmission": False
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_powerplant1
    "PB_Weathermachine_lightning_powerplant": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 20608,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 1,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 1,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 32.68158,
                            "y": 32.68158,
                            "z": 60.227192
                        },
                        "TimeBetweenEmissions": 2.9333334,
                        "TimeBetweenEmissionsRandom": 3,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 0.06666667,
                        "ParticleLifeRandom": 0.13333334,
                        "InitialDirection": {
                            "x": 2.27,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "ParticleSize": {
                            "x": 400,
                            "y": 120
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 5.5032956e-10,
                                "y": 5.51155e-40
                            },
                            {
                                "x": 7.3469e-40,
                                "y": 1.0684252e-34
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "PB_Weathermachine_lightning",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 204
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 84,
                            "green": 59.000004,
                            "blue": 211.00002,
                            "alpha": 127.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0,
                            "y": 0.75
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 1,
                            "y": 0.25
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 30,
                        "StartRotateRandom": 30,
                        "EndRotate": 30,
                        "EndRotateRandom": 30
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.25
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.5
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.5
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.75
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_weathermachine, pb_weathermachine_activated
    "PB_Weathermachine_lightning_weathermachine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 60544,
                    "EmitterPropsId": 53408,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 30,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 30,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 32.945496,
                            "y": 32.945496,
                            "z": 32.94549
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 0,
                        "ParticleLife": 0.2,
                        "ParticleLifeRandom": 0,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.99999994
                        },
                        "InitialDirectionRandom": {
                            "x": 0.1,
                            "y": 0.1,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": 2147483647,
                        "Color": {
                            "red": 127,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.78e-43,
                                "y": 8.9981977e-32
                            },
                            {
                                "x": 2.3e-43,
                                "y": 2.29602e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "PB_Weathermachine_lightning",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": None,
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0,
                            "y": 0.75
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 1,
                            "y": 0.25
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 303.2125,
                            "y": 121.284996
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 121.284996,
                            "y": 24.257
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 180,
                        "StartRotateRandom": 360,
                        "EndRotate": 0,
                        "EndRotateRandom": 0
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 9.554194,
                        "RadiusGap": 0.606425,
                        "UseSphereEmission": False
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.33,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 303.2125,
                                    "y": 121.284996
                                },
                                "MidSizeBias": {
                                    "x": 0,
                                    "y": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.25
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.5
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.5
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.75
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_weathertower1
    "PB_Weathermachine_lightning_weathertower": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 60544,
                    "EmitterPropsId": 53408,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 30,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 30,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 22.952534,
                            "y": 22.95253,
                            "z": 22.95253
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 0,
                        "ParticleLife": 0.2,
                        "ParticleLifeRandom": 0,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.69668186
                        },
                        "InitialDirectionRandom": {
                            "x": 0.069668196,
                            "y": 0.06966819,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": 2097151999,
                        "Color": {
                            "red": 124,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.78e-43,
                                "y": 8.9981977e-32
                            },
                            {
                                "x": 2.3e-43,
                                "y": 2.29602e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "PB_Weathermachine_lightning",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": None,
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0,
                            "y": 0.75
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 1,
                            "y": 0.25
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 174.1705,
                            "y": 69.668205
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 69.6682,
                            "y": 13.9336405
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 180,
                        "StartRotateRandom": 360,
                        "EndRotate": 0,
                        "EndRotateRandom": 0
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 48.692417,
                        "RadiusGap": 0.348341,
                        "UseSphereEmission": False
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.33,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 174.1705,
                                    "y": 69.668205
                                },
                                "MidSizeBias": {
                                    "x": 0,
                                    "y": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.25
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.5
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.5
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.75
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_weathermachine, pb_weathermachine_activated
    "TMP_resourceGold_Sparkle_weathermachine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 61584,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 40,
                    "EmitterStandard": {
                        "Seed": 3,
                        "MaxParticles": 40,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 12.542441,
                            "y": 11.402219,
                            "z": 0.99999994
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 50.00002,
                        "InitialVelocityRandom": 30.000011,
                        "ParticleLife": 1.2,
                        "ParticleLifeRandom": 1.5,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.99999994
                        },
                        "InitialDirectionRandom": {
                            "x": 0.10000004,
                            "y": 0.10000004,
                            "z": 0.49999997
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 9.69979e-30,
                                "y": 9.699794e-30
                            },
                            {
                                "x": 9.699796e-30,
                                "y": 7.34688e-40
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "TMP_resourceGold_Sparkle",
                            "TexPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 108.00001,
                            "green": 108.00001,
                            "blue": 108.00001,
                            "alpha": 255
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 6.06425,
                            "y": 6.06425
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 2.4257,
                            "y": 2.4257
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 360,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 1.0000004,
                        "RadiusGap": 0.606425,
                        "UseSphereEmission": True
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 149,
                                    "green": 255,
                                    "blue": 251.00002,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.15,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 81,
                                    "green": 126.00001,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_blacksmith1, pb_blacksmith2, pb_blacksmith3
    "fire_blacksmith": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 20608,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 80,
                    "EmitterStandard": {
                        "Seed": 3,
                        "MaxParticles": 80,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 46.281605,
                            "y": 20.0679,
                            "z": 0.99999994
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 60.000023,
                        "InitialVelocityRandom": 30.000011,
                        "ParticleLife": 1.2,
                        "ParticleLifeRandom": 1.5,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.99999994
                        },
                        "InitialDirectionRandom": {
                            "x": 0.10000004,
                            "y": 0.10000002,
                            "z": 0.49999997
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 0.25,
                                "y": 0.25
                            },
                            {
                                "x": 3.5966693e-24,
                                "y": 3.596674e-24
                            },
                            {
                                "x": 3.596674e-24,
                                "y": 3.59666e-24
                            }
                        ],
                        "ParticleTexture": None,
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 2.55
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 108.00001,
                            "green": 108.00001,
                            "blue": 108.00001,
                            "alpha": 2.55
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 3,
                            "y": 3
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 1.5,
                            "y": 1.5
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 360,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 0,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.15,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 127.5,
                                    "blue": 0,
                                    "alpha": 204
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_ironmine2, pb_ironmine3
    "fire_ironmine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 20608,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 80,
                    "EmitterStandard": {
                        "Seed": 3,
                        "MaxParticles": 80,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 46.281586,
                            "y": 20.06789,
                            "z": 0.99999994
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 59.999996,
                        "InitialVelocityRandom": 29.999998,
                        "ParticleLife": 1.2,
                        "ParticleLifeRandom": 1.5,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.99999994
                        },
                        "InitialDirectionRandom": {
                            "x": 0.09999999,
                            "y": 0.09999996,
                            "z": 0.49999997
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 0.25,
                                "y": 0.25
                            },
                            {
                                "x": 3.102e-42,
                                "y": 2.204056e-39
                            },
                            {
                                "x": 1.102389e-39,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": None,
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 2.55
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 108.00001,
                            "green": 108.00001,
                            "blue": 108.00001,
                            "alpha": 2.55
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 2.999998,
                            "y": 2.999998
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 1.499999,
                            "y": 1.499999
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 360,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 0,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.15,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 127.5,
                                    "blue": 0,
                                    "alpha": 204
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_silvermine2, pb_silvermine3
    "fire_silvermine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 20608,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 80,
                    "EmitterStandard": {
                        "Seed": 3,
                        "MaxParticles": 80,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 46.281605,
                            "y": 20.0679,
                            "z": 0.9999999
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 60.000023,
                        "InitialVelocityRandom": 30.000011,
                        "ParticleLife": 1.2,
                        "ParticleLifeRandom": 1.5,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.9999999
                        },
                        "InitialDirectionRandom": {
                            "x": 0.10000004,
                            "y": 0.10000002,
                            "z": 0.49999994
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 0.25,
                                "y": 0.25
                            },
                            {
                                "x": 2.8098668e-34,
                                "y": 2.204056e-39
                            },
                            {
                                "x": 1.102389e-39,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": None,
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 2.55
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 108.00001,
                            "green": 108.00001,
                            "blue": 108.00001,
                            "alpha": 2.55
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 3,
                            "y": 3
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 1.5,
                            "y": 1.5
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 360,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 0,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.15,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 127.5,
                                    "blue": 0,
                                    "alpha": 204
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_blacksmith1, pb_blacksmith2, pb_blacksmith3
    "smoke10_blacksmith": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 75,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 75,
                        "Force": {
                            "x": 50.71419,
                            "y": -5.2453665e-06,
                            "z": -108.756935
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 5,
                            "y": 5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.5,
                        "TimeBetweenEmissionsRandom": 0.33333334,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 200,
                        "InitialVelocityRandom": 100,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 2.2e-44,
                                "y": 2.4e-44
                            },
                            {
                                "x": 2.4e-44,
                                "y": 2.4e-44
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                183,
                                81,
                                184
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 38,
                            "green": 38,
                            "blue": 38,
                            "alpha": 127.5
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 50,
                            "y": 50
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 300,
                            "y": 600
                        },
                        "EndSizeRandom": {
                            "x": 200,
                            "y": 400
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 51
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 150,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 140
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 300
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 400
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 500
                                },
                                "MidSizeBias": {
                                    "x": 200,
                                    "y": 400
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_brickworks1, pb_brickworks2
    "smoke10_brickworks": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 75,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 75,
                        "Force": {
                            "x": 50.714108,
                            "y": 3.3649143e-05,
                            "z": -108.75697
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.5,
                        "TimeBetweenEmissionsRandom": 0.33333334,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 200,
                        "InitialVelocityRandom": 100,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 2.2e-44,
                                "y": 2.4e-44
                            },
                            {
                                "x": 2.4e-44,
                                "y": 2.4e-44
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                98,
                                95,
                                97
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 38,
                            "green": 38,
                            "blue": 38,
                            "alpha": 127.5
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 50,
                            "y": 50
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 300,
                            "y": 600
                        },
                        "EndSizeRandom": {
                            "x": 200,
                            "y": 400
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 51
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 150,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 140
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 300
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 400
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 500
                                },
                                "MidSizeBias": {
                                    "x": 200,
                                    "y": 400
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_ironmine2, pb_ironmine3
    "smoke10_ironmine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 75,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 75,
                        "Force": {
                            "x": 47.69403,
                            "y": -5.2453665e-06,
                            "z": -110.11484
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 4.999997,
                            "y": 4.999997,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.5,
                        "TimeBetweenEmissionsRandom": 0.33333334,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 200,
                        "InitialVelocityRandom": 100,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 1.9999989,
                            "y": 1.9999989,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 0.9453605,
                                "y": 2.204056e-39
                            },
                            {
                                "x": 1.10239e-39,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 38,
                            "green": 38,
                            "blue": 38,
                            "alpha": 127.5
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 49.99997,
                            "y": 49.99997
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 299.99982,
                            "y": 599.99963
                        },
                        "EndSizeRandom": {
                            "x": 199.99988,
                            "y": 399.99976
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 51
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 149.99991,
                                    "y": 199.99988
                                },
                                "MidSizeBias": {
                                    "x": 99.99994,
                                    "y": 139.99992
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 199.99988,
                                    "y": 299.99982
                                },
                                "MidSizeBias": {
                                    "x": 99.99994,
                                    "y": 399.99976
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 199.99988,
                                    "y": 499.9997
                                },
                                "MidSizeBias": {
                                    "x": 199.99988,
                                    "y": 399.99976
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # cb_mint1, pb_mint1, pb_mint2
    "smoke10_mint": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 75,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 75,
                        "Force": {
                            "x": 50.714157,
                            "y": -5.2453743e-06,
                            "z": -108.75696
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.5,
                        "TimeBetweenEmissionsRandom": 0.33333334,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 200,
                        "InitialVelocityRandom": 100,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.42473075e-30,
                                "y": 5.5113e-40
                            },
                            {
                                "x": 7.34688e-40,
                                "y": 1.0684096e-34
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 38,
                            "green": 38,
                            "blue": 38,
                            "alpha": 127.5
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 50,
                            "y": 50
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 300,
                            "y": 600
                        },
                        "EndSizeRandom": {
                            "x": 200,
                            "y": 400
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 51
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 150,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 140
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 300
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 400
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 500
                                },
                                "MidSizeBias": {
                                    "x": 200,
                                    "y": 400
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_sawmill2
    "smoke10_sawmill": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 59536,
                    "EmitterPropsId": 60576,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 50,
                    "EmitterStandard": {
                        "Seed": 2,
                        "MaxParticles": 50,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 140.81519,
                            "y": 5,
                            "z": 42.69139
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 30,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0.99999994,
                            "y": 0,
                            "z": 0
                        },
                        "InitialDirectionRandom": {
                            "x": 0.19999999,
                            "y": 0.2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 2e-44,
                                "y": 2e-44
                            },
                            {
                                "x": 2e-44,
                                "y": 2.1e-44
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 27.000002,
                            "green": 36,
                            "blue": 38,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 40,
                            "y": 40
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 90,
                            "y": 90
                        },
                        "EndSizeRandom": {
                            "x": 100,
                            "y": 140
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 35,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 204
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_silvermine2, pb_silvermine3
    "smoke10_silvermine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 75,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 75,
                        "Force": {
                            "x": 47.69405,
                            "y": -5.2453665e-06,
                            "z": -110.11484
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 4.9999995,
                            "y": 4.9999995,
                            "z": 0.49999997
                        },
                        "TimeBetweenEmissions": 0.5,
                        "TimeBetweenEmissionsRandom": 0.33333334,
                        "NumParticlesPerEmission": 5,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 199.99998,
                        "InitialVelocityRandom": 99.99999,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 31.999998
                        },
                        "InitialDirectionRandom": {
                            "x": 1.9999999,
                            "y": 1.9999999,
                            "z": 0.019999998
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 2.5397143e-34,
                                "y": 2.204056e-39
                            },
                            {
                                "x": 1.102387e-39,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 38,
                            "green": 38,
                            "blue": 38,
                            "alpha": 127.5
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 50,
                            "y": 50
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 300,
                            "y": 600
                        },
                        "EndSizeRandom": {
                            "x": 200,
                            "y": 400
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 51
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 150,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 140
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 300
                                },
                                "MidSizeBias": {
                                    "x": 100,
                                    "y": 400
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 200,
                                    "y": 500
                                },
                                "MidSizeBias": {
                                    "x": 200,
                                    "y": 400
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_sulfurmine2, pb_sulfurmine3
    "smoke10_sulfurmine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 59536,
                    "EmitterPropsId": 60576,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 15,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 15,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 357.11655,
                            "y": 88.13699,
                            "z": 0.49999994
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 30,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 31.999996
                        },
                        "InitialDirectionRandom": {
                            "x": 1.9999999,
                            "y": 2,
                            "z": 0.019999998
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 2.8557408,
                                "y": 0
                            },
                            {
                                "x": 3e-45,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                241,
                                156,
                                195
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 27.000002,
                            "green": 36,
                            "blue": 38,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 27.000002,
                            "green": 36,
                            "blue": 38,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 150,
                            "y": 150
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 350,
                            "y": 350
                        },
                        "EndSizeRandom": {
                            "x": 100,
                            "y": 140
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 186,
                                    "green": 199.00002,
                                    "blue": 35,
                                    "alpha": 63.75
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 186,
                                    "green": 199.00002,
                                    "blue": 35,
                                    "alpha": 63.75
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_weathermachine, pb_weathermachine_activated
    "smoke10_weathermachine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 18528,
                    "EmitterPropsId": 60544,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 20,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 20,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.5,
                            "y": 0.5000002,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 30.000011,
                        "InitialVelocityRandom": 20.000008,
                        "ParticleLife": 1.3333334,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": 212357379,
                        "Color": {
                            "red": 12,
                            "green": 168,
                            "blue": 81,
                            "alpha": 3
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 8.4e-44,
                                "y": 8.988225e-32
                            },
                            {
                                "x": 1.98e-43,
                                "y": 2.295894e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": None,
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 242.56999,
                            "y": 242.56999
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 606.425,
                            "y": 606.425
                        },
                        "EndSizeRandom": {
                            "x": 24.257,
                            "y": 1.21285
                        }
                    },
                    "Rotate": None,
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 7.60148,
                        "RadiusGap": 0.606425,
                        "UseSphereEmission": True
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_weathertower1
    "smoke10_weathertower": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 18528,
                    "EmitterPropsId": 60544,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 20,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 20,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0.34834102,
                            "y": 0.3483412,
                            "z": 0.34834096
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 20.900473,
                        "InitialVelocityRandom": 13.933648,
                        "ParticleLife": 1.3333334,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.6966819
                        },
                        "InitialDirectionRandom": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": 430461187,
                        "Color": {
                            "red": 25,
                            "green": 168,
                            "blue": 81,
                            "alpha": 3
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 8.4e-44,
                                "y": 8.988225e-32
                            },
                            {
                                "x": 1.98e-43,
                                "y": 2.295894e-39
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": None,
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 139.3364,
                            "y": 139.33641
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 348.341,
                            "y": 348.341
                        },
                        "EndSizeRandom": {
                            "x": 13.93364,
                            "y": 0.69668204
                        }
                    },
                    "Rotate": None,
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": {
                        "Radius": 43.231552,
                        "RadiusGap": 0.34834102,
                        "UseSphereEmission": True
                    },
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_sulfurmine2, pb_sulfurmine3
    "sulfur_spray_sulfurmine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 30816,
                    "EmitterPropsId": 31856,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 35,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 35,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 0,
                            "y": 28.219385,
                            "z": 2.1707227
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 90,
                        "InitialVelocityRandom": 30,
                        "ParticleLife": 0.93333334,
                        "ParticleLifeRandom": 0.2,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.1,
                            "y": 0.1,
                            "z": 0
                        },
                        "ParticleSize": {
                            "x": 75,
                            "y": 75
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 9.016841e-32,
                                "y": 4e-45
                            },
                            {
                                "x": 0,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "sulfur_spray",
                            "TexPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                232,
                                66,
                                195
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 0,
                        "EndRotate": 0,
                        "EndRotateRandom": 50.000004
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 255,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_brickworks1, pb_brickworks2
    "fire_brickworks": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 20608,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 80,
                    "EmitterStandard": {
                        "Seed": 3,
                        "MaxParticles": 80,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 46.281612,
                            "y": 20.0679,
                            "z": 0.9999998
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 0,
                        "InitialVelocity": 60.00003,
                        "InitialVelocityRandom": 30.000015,
                        "ParticleLife": 1.2,
                        "ParticleLifeRandom": 1.5,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 0.9999998
                        },
                        "InitialDirectionRandom": {
                            "x": 0.100000046,
                            "y": 0.10000002,
                            "z": 0.4999999
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 0.25,
                                "y": 0.25
                            },
                            {
                                "x": 3.5966693e-24,
                                "y": 3.596674e-24
                            },
                            {
                                "x": 3.596674e-24,
                                "y": 3.59666e-24
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                183,
                                81,
                                184
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 2.55
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 108.00001,
                            "green": 108.00001,
                            "blue": 108.00001,
                            "alpha": 2.55
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": None,
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 3,
                            "y": 3
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 1.5,
                            "y": 1.5
                        },
                        "EndSizeRandom": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 360,
                        "EndRotateRandom": 180
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 255,
                                    "blue": 0,
                                    "alpha": 127.5
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.15,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 255,
                                    "green": 127.5,
                                    "blue": 0,
                                    "alpha": 204
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": None
                }
            ]
        }
    },
    # pb_blacksmith1, pb_blacksmith2, pb_blacksmith3
    "embers_blacksmith": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 60,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 60,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 5,
                            "y": 5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 60,
                        "InitialVelocityRandom": 40,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.33e-42,
                                "y": 1.309e-42
                            },
                            {
                                "x": 1.345e-42,
                                "y": 1.28e-42
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                98,
                                95,
                                97
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 235.00002,
                            "blue": 122.00001,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 40,
                            "y": 20
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 240,
                            "y": 240
                        },
                        "EndSizeRandom": {
                            "x": 40,
                            "y": 80
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 89,
                                    "green": 67,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 6.0000005,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 12.75
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 120,
                                    "y": 80
                                },
                                "MidSizeBias": {
                                    "x": 20,
                                    "y": 28
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 40,
                                    "y": 120
                                },
                                "MidSizeBias": {
                                    "x": 20,
                                    "y": 80
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 160,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 40,
                                    "y": 80
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_brickworks1, pb_brickworks2
    "embers_brickworks": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 60,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 60,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 5,
                            "y": 5,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 60,
                        "InitialVelocityRandom": 40,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 1.33e-42,
                                "y": 1.309e-42
                            },
                            {
                                "x": 1.345e-42,
                                "y": 1.28e-42
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                183,
                                81,
                                184
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 235.00002,
                            "blue": 122.00001,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 40,
                            "y": 20
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 240,
                            "y": 240
                        },
                        "EndSizeRandom": {
                            "x": 40,
                            "y": 80
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 89,
                                    "green": 67,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 6.0000005,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 12.75
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 120,
                                    "y": 80
                                },
                                "MidSizeBias": {
                                    "x": 20,
                                    "y": 28
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 40,
                                    "y": 120
                                },
                                "MidSizeBias": {
                                    "x": 20,
                                    "y": 80
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 160,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 40,
                                    "y": 80
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_ironmine2, pb_ironmine3
    "embers_ironmine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 60,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 60,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 4.999997,
                            "y": 4.999997,
                            "z": 0.5
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 60,
                        "InitialVelocityRandom": 40,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 32
                        },
                        "InitialDirectionRandom": {
                            "x": 1.9999989,
                            "y": 1.9999988,
                            "z": 0.02
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 7.892929,
                                "y": 2.204056e-39
                            },
                            {
                                "x": 1.10239e-39,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                28,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 235.00002,
                            "blue": 122.00001,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 39.999977,
                            "y": 19.999989
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 239.99986,
                            "y": 239.99986
                        },
                        "EndSizeRandom": {
                            "x": 39.999977,
                            "y": 79.999954
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 89,
                                    "green": 67,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 6.0000005,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 12.75
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 119.99993,
                                    "y": 79.999954
                                },
                                "MidSizeBias": {
                                    "x": 19.999989,
                                    "y": 27.999983
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 39.999977,
                                    "y": 119.99993
                                },
                                "MidSizeBias": {
                                    "x": 19.999989,
                                    "y": 79.999954
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 159.99991,
                                    "y": 199.99988
                                },
                                "MidSizeBias": {
                                    "x": 39.999977,
                                    "y": 79.999954
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_silvermine2, pb_silvermine3
    "embers_silvermine": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 64672,
                    "EmitterPropsId": 49328,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 60,
                    "EmitterStandard": {
                        "Seed": 0,
                        "MaxParticles": 60,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 4.9999995,
                            "y": 4.9999995,
                            "z": 0.49999997
                        },
                        "TimeBetweenEmissions": 0.033333335,
                        "TimeBetweenEmissionsRandom": 0.033333335,
                        "NumParticlesPerEmission": 3,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 59.999996,
                        "InitialVelocityRandom": 39.999996,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 31.999998
                        },
                        "InitialDirectionRandom": {
                            "x": 1.9999999,
                            "y": 1.9999998,
                            "z": 0.019999998
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 6.3e-44,
                                "y": 2.204056e-39
                            },
                            {
                                "x": 1.102389e-39,
                                "y": 0
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 235.00002,
                            "blue": 122.00001,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 40,
                            "y": 20
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 240,
                            "y": 240
                        },
                        "EndSizeRandom": {
                            "x": 40,
                            "y": 80
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 89,
                                    "green": 67,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 6.0000005,
                                    "blue": 0,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 12.75
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": {
                        "List": [
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 120,
                                    "y": 80
                                },
                                "MidSizeBias": {
                                    "x": 20,
                                    "y": 28
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 40,
                                    "y": 120
                                },
                                "MidSizeBias": {
                                    "x": 20,
                                    "y": 80
                                }
                            },
                            {
                                "Time": 0.75,
                                "TimeBias": 0,
                                "MidSize": {
                                    "x": 160,
                                    "y": 200
                                },
                                "MidSizeBias": {
                                    "x": 40,
                                    "y": 80
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_powerplant1
    "PB_Weathermachine_lightning_burst_powerplant": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 19568,
                    "EmitterPropsId": 60560,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 41,
                    "EmitterStandard": {
                        "Seed": 1,
                        "MaxParticles": 41,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 32.68158,
                            "y": 32.68158,
                            "z": 60.227192
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 13,
                        "NumParticlesPerEmissionRandom": 23,
                        "InitialVelocity": 0,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 0.06666667,
                        "ParticleLifeRandom": 0.13333334,
                        "InitialDirection": {
                            "x": 2.27,
                            "y": 0,
                            "z": 1
                        },
                        "InitialDirectionRandom": {
                            "x": 0.5,
                            "y": 0.5,
                            "z": 0.5
                        },
                        "ParticleSize": {
                            "x": 200,
                            "y": 60
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 4.65e-43,
                                "y": 6.383398e-10
                            },
                            {
                                "x": 6.82e-43,
                                "y": 4.59184e-40
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "PB_Weathermachine_lightning",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 255,
                            "green": 255,
                            "blue": 255,
                            "alpha": 204
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 84,
                            "green": 59.000004,
                            "blue": 211.00002,
                            "alpha": 127.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0,
                            "y": 0.75
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 1,
                            "y": 0.25
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": None,
                    "Rotate": {
                        "StartRotate": 30,
                        "StartRotateRandom": 30,
                        "EndRotate": 30,
                        "EndRotateRandom": 30
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": {
                        "Radius": 76.25696,
                        "RadiusGap": 0.5,
                        "Height": 60.227192,
                        "UseCircleEmission": False,
                        "DirRotation": 0
                    },
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": None,
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.25
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.5
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0,
                                    "v": 0.5
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 1,
                                    "v": 0.75
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
    # pb_sawmill2
    "smoke10_rising_sawmill": {
        "ParticleStandard": {
            "Flags": 3,
            "Emitters": [
                {
                    "ParticlePropsId": 59536,
                    "EmitterPropsId": 60576,
                    "EmitterFlags": 127,
                    "MaxParticlesPerBatch": 25,
                    "EmitterStandard": {
                        "Seed": 2,
                        "MaxParticles": 25,
                        "Force": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterPosition": {
                            "x": 0,
                            "y": 0,
                            "z": 0
                        },
                        "EmitterSize": {
                            "x": 57.711147,
                            "y": 5,
                            "z": 0.49999994
                        },
                        "TimeBetweenEmissions": 0,
                        "TimeBetweenEmissionsRandom": 0,
                        "NumParticlesPerEmission": 1,
                        "NumParticlesPerEmissionRandom": 1,
                        "InitialVelocity": 30,
                        "InitialVelocityRandom": 20,
                        "ParticleLife": 2,
                        "ParticleLifeRandom": 0.33333334,
                        "InitialDirection": {
                            "x": 0,
                            "y": 0,
                            "z": 31.999996
                        },
                        "InitialDirectionRandom": {
                            "x": 2,
                            "y": 2,
                            "z": 0.019999998
                        },
                        "ParticleSize": {
                            "x": 1,
                            "y": 1
                        },
                        "ParticleSizeSeriMisstake": -2130706433,
                        "Color": {
                            "red": 128,
                            "green": 255,
                            "blue": 255,
                            "alpha": 255
                        },
                        "TextureCoordinates": [
                            {
                                "x": 0,
                                "y": 0
                            },
                            {
                                "x": 1,
                                "y": 1
                            },
                            {
                                "x": 5,
                                "y": 2.204055e-39
                            },
                            {
                                "x": 7.35046e-40,
                                "y": -5
                            }
                        ],
                        "ParticleTexture": {
                            "texture": "smoke10",
                            "TexPadding": [
                                0
                            ],
                            "textureAlpha": "",
                            "TextureAlphaPadding": [
                                0,
                                0,
                                0,
                                0
                            ],
                            "FilterAddressing": {
                                "FilterMode": "Linear_MipMap_Linear",
                                "AddressModeU": "Wrap",
                                "AddressModeV": "Wrap"
                            },
                            "UnusedInt1": 0,
                            "extension": {}
                        },
                        "ParticleRotation": 0
                    },
                    "Color": {
                        "StartColor": {
                            "red": 27.000002,
                            "green": 36,
                            "blue": 38,
                            "alpha": 255
                        },
                        "StartColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        },
                        "EndColor": {
                            "red": 69,
                            "green": 69,
                            "blue": 69,
                            "alpha": 25.5
                        },
                        "EndColorRandom": {
                            "red": 0,
                            "green": 0,
                            "blue": 0,
                            "alpha": 0
                        }
                    },
                    "TextureCoordinates": {
                        "StartUV0": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV0": {
                            "x": 0.90000004,
                            "y": 0
                        },
                        "EndUV0Random": {
                            "x": 0,
                            "y": 0
                        },
                        "StartUV1": {
                            "x": 0.1,
                            "y": 1
                        },
                        "StartUV1Random": {
                            "x": 0,
                            "y": 0
                        },
                        "EndUV1": {
                            "x": 1,
                            "y": 1
                        },
                        "EndUV1Random": {
                            "x": 0,
                            "y": 0
                        }
                    },
                    "Matrix": None,
                    "ParticleSize": {
                        "StartSize": {
                            "x": 75,
                            "y": 75
                        },
                        "StartSizeRandom": {
                            "x": 0,
                            "y": 0
                        },
                        "EndSize": {
                            "x": 170,
                            "y": 170
                        },
                        "EndSizeRandom": {
                            "x": 100,
                            "y": 140
                        }
                    },
                    "Rotate": {
                        "StartRotate": 0,
                        "StartRotateRandom": 5,
                        "EndRotate": 0,
                        "EndRotateRandom": 45
                    },
                    "Tank": {
                        "UpdateFlags": -1,
                        "EmitterFlags": -1,
                        "SourceBlend": 2,
                        "DestinationBlend": 2,
                        "VertexAlphaBlending": True
                    },
                    "AdvPointList": None,
                    "AdvCircle": None,
                    "AdvSphere": None,
                    "AdvEmittingEmitter": None,
                    "AdvMultiColor": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 35,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 2,
                                    "green": 2,
                                    "blue": 2,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.25,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 38,
                                    "green": 38,
                                    "blue": 38,
                                    "alpha": 255
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidColor": {
                                    "red": 55.000004,
                                    "green": 55.000004,
                                    "blue": 55.000004,
                                    "alpha": 204
                                },
                                "MidColorBias": {
                                    "red": 0,
                                    "green": 0,
                                    "blue": 0,
                                    "alpha": 0
                                }
                            }
                        ]
                    },
                    "AdvMultiTexCoords": None,
                    "AdvMultiSize": None,
                    "AdvMultiTexCoordsStep": {
                        "List": [
                            {
                                "Time": 0.1,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.1,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.2,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.2,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.2,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.3,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.3,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.3,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.4,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.4,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.4,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.5,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.5,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.5,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.6,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.6,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.6,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.7,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.7,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.7,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.8,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            },
                            {
                                "Time": 0.8,
                                "TimeBias": 0,
                                "MidUV0": {
                                    "u": 0.8,
                                    "v": 0
                                },
                                "MidUV0Bias": {
                                    "u": 0,
                                    "v": 0
                                },
                                "MidUV1": {
                                    "u": 0.90000004,
                                    "v": 1
                                },
                                "MidUV1Bias": {
                                    "u": 0,
                                    "v": 0
                                }
                            }
                        ]
                    }
                }
            ]
        }
    },
}

# Additional payloads seen under each catalog preset, keyed by their fingerprints.
PARTICLE_EFFECT_VARIANTS = {
    "PB_Weathermachine_lightning_burst_powerplant": ("powerplant", (
    )),
    "PB_Weathermachine_lightning_powerplant": ("powerplant", (
        "36fe8f2596302edba5d773d19d2005d7b97e2f85746455190e2ab6ce154ed4bf",
        "5ff4666fd2551deedd98e033d160ff113ed47eb6afc4affdaa749a4c9fa94eb9",
    )),
    "PB_Weathermachine_lightning_weathermachine": ("weathermachine", (
        "8cd6c1ac4c63baa5325cb607fa62b2c78009c6b3d559346532077b3953b03d9c",
    )),
    "PB_Weathermachine_lightning_weathertower": ("weathertower", (
    )),
    "TMP_resourceGold_Sparkle_weathermachine": ("weathermachine", (
        "a4ab6d6855cdb5272a9af516eca9feb9ecc5649580bc57622dd103ff70756846",
    )),
    "embers_blacksmith": ("blacksmith", (
        "32fecbc2180d35bd961183f691b81e7a4dda2f977673207621afd6aa38cc413b",
        "85ee6bd86498be85ed67ad0ad4e21505e977d5e2e1235006fae9868ba322c950",
        "cbc5ad59fa1b3eb87f6abf8e564dc61cd0ac474314e577f745e371602a4b1835",
        "d3fe7dc02c3e94563297ad1d963bdb63a2c75e9a9cbe61be33ea709c845ea68e",
        "f03d5e6599876760e65d6b4feccec7e4e64b9f8b7e798da211309eb3b769f11c",
    )),
    "embers_brickworks": ("brickworks", (
        "ca638ded37ba2e7f6c2145f4d8958a9b511dabb9edf20150bd018f2b5ff2bf67",
    )),
    "embers_ironmine": ("ironmine", (
        "7d2dea059a07f28ca9b709aadc5e30c05f475e4008f43e146569a6c7b6c21d8c",
    )),
    "embers_silvermine": ("silvermine", (
        "e240dfeb770f8e00896dd059807c491df3c5799f1776418b37094516e4b85860",
    )),
    "fire_blacksmith": ("blacksmith", (
        "2137f02a9f463246a995b7a1f92b81a07cf4c80441764229fd1743f854ec476a",
        "56add2e89c799da5275c784153739a2530304bd03c6c78a9bbc73eab7c88f0f4",
        "a00ca20bd0fa7e198f57be7fdd9b9dfa09e546d4b0cc07ce29b39d4c5f62a937",
        "c7db18dbe50ce1ddcce1c2bf10c5cea2c4a56cde6ad5fe354f736fbae803f1ce",
    )),
    "fire_brickworks": ("brickworks", (
        "6b15b25a54036b38046db898354e2ce4c3b44b018ac5c3b088b586dd81a7edde",
    )),
    "fire_ironmine": ("ironmine", (
        "af19d8db66c1a4852c711f0b4c03e480ee42201a5d5a4255cb14753a1336f36b",
    )),
    "fire_silvermine": ("silvermine", (
        "628ea1fe398524da542678cbc6aafb5084077d495e27a50b59adf313557d09c7",
    )),
    "smoke10_blacksmith": ("blacksmith", (
        "47902d69936559e86de1b043b04364a57dc7dc1cc1e79d7c6c944d1eb066b06d",
        "4876518ce7bf1e35b683141a7d0286404c997ba11c86028843f054e81228094a",
        "5ac446fd3470bc0768a57eafd7ecc0b2d5b58056d3644b39d882ba7262faf4f2",
        "6cccf757601772d2bb669c59edb419f24062843acd988ac3d9b2849edd73e666",
        "e50e87929025774b7ceaf6578a7209afa32c30187b85d4c60bfa256e3a6e61a5",
    )),
    "smoke10_brickworks": ("brickworks", (
        "781783b7dc16a14694edce289373f278b9f59b8752d4cbd70e08bec904e2e366",
        "b09e20268fb7e6d79fd24b347c9d55e9e72d1fe41b21f24fd9776088cb452c04",
        "b0c9f1d8e00ea7758dcb8faaab37e7d6e2fc15363ee3c8331d6906f7016f1267",
    )),
    "smoke10_ironmine": ("ironmine", (
    )),
    "smoke10_mint": ("mint", (
        "21281c687f63108f583758593c4760d9ead6dc5f1335d408a56afd5e9626f0e2",
        "7893fadd864df5ccac76a6be5070427c1a6ba80f51a2e68de170bd5ed9491be1",
    )),
    "smoke10_rising_sawmill": ("sawmill", (
        "8394f9063a084db212400fb89be53a48b9b9ca4dd649fb5a1ff5c4464b60b943",
    )),
    "smoke10_sawmill": ("sawmill", (
    )),
    "smoke10_silvermine": ("silvermine", (
        "3d81ccd104db80b09d888888767c2fb20ec87d4c74f80ef79c68055ee10f136d",
    )),
    "smoke10_sulfurmine": ("sulfurmine", (
        "761e2c4fad86c581600fc303e333bf44375edf57e79c7fcade7661dafbf951fe",
    )),
    "smoke10_weathermachine": ("weathermachine", (
        "ae6511db01a7dbffdeb40ac34e118fb4428810c94e590d87c508e6786aaa3a47",
    )),
    "smoke10_weathertower": ("weathertower", (
    )),
    "sulfur_spray_sulfurmine": ("sulfurmine", (
        "7459d26167a5804212a97002c252f6811e88370da2b1b42f566e7c86610c2fe6",
        "b2803415372de09ce52f150b09071dfb1ede2c3465db49065b69533370862ea3",
        "ef80f9f5ec6c59d3edfaa2e11c19f203a7324eb28565de899e778e9b149d5aff",
        "f671d367a8a573e5ad60d9c669a4368632f7376119a41c9dc377ed2e7004eafc",
    )),
}

# Enum values assigned to older particle presets.
PARTICLE_EFFECT_RETIRED_IDS = {
    "PB_Weathermachine_lightning_powerplant": (14, 15, 16),
    "PB_Weathermachine_lightning_weathermachine": (17, 18),
    "PB_Weathermachine_lightning_weathertower": (19,),
    "TMP_resourceGold_Sparkle_weathermachine": (20, 21),
    "fire_blacksmith": (22,),
    "fire_brickworks": (72,),
    "fire_ironmine": (23, 24),
    "fire_silvermine": (25, 26),
    "smoke10_blacksmith": (27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42),
    "smoke10_brickworks": (43, 44, 45, 46, 47, 48, 49),
    "smoke10_ironmine": (50, 51, 52),
    "smoke10_mint": (53, 54, 55),
    "smoke10_sawmill": (56, 57, 58),
    "smoke10_silvermine": (59, 60, 61, 62),
    "smoke10_sulfurmine": (63, 64),
    "smoke10_weathermachine": (65, 66),
    "smoke10_weathertower": (67,),
    "sulfur_spray_sulfurmine": (68, 69, 70, 71),
}

# Secondary effects that were previously included in the primary preset.
PARTICLE_EFFECT_SPLITS = {
    "PB_Weathermachine_lightning_powerplant": "PB_Weathermachine_lightning_burst_powerplant",
    "fire_blacksmith": "embers_blacksmith",
    "fire_brickworks": "embers_brickworks",
    "fire_ironmine": "embers_ironmine",
    "fire_silvermine": "embers_silvermine",
    "smoke10_sawmill": "smoke10_rising_sawmill",
}
