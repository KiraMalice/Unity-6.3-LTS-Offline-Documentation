---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxCurve-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxCurve-ctor.html"
source_sha256: e8165266e6d241e3a2fb77b55ef3609d024ab854c25d78b3c91d8410a7c42951
---

# ParticleSystem.MinMaxCurve Constructor

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve(float constant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| constant | Constant value. |

### Description

A single constant value for the entire curve.

---

## Declaration

```csharp
public ParticleSystem.MinMaxCurve(float multiplier,
AnimationCurve curve);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scalar | A multiplier to apply to the curve. |
| curve | A single curve to evaluate against. |

### Description

Use one curve when evaluating numbers along this Min-Max curve.

---

## Declaration

```csharp
public ParticleSystem.MinMaxCurve(float multiplier,
AnimationCurve min,
AnimationCurve max);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scalar | A multiplier to apply to the curves. |
| min | The curve describing the minimum values to be evaluated. |
| max | The curve describing the maximum values to be evaluated. |

### Description

Randomly select values based on the interval between the minimum and maximum curves.

---

## Declaration

```csharp
public ParticleSystem.MinMaxCurve(float min,
float max);
```

### Parameters

| Parameter | Description |
| --- | --- |
| min | The constant describing the minimum values to be evaluated. |
| max | The constant describing the maximum values to be evaluated. |

### Description

Randomly select values based on the interval between the minimum and maximum constants.
