---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxGradient-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxGradient-ctor.html"
source_sha256: cc25a2bf27f140d1bf70d7904556e31caf0a99589e5e63754b4dd2f566521b80
---

# ParticleSystem.MinMaxGradient Constructor

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxGradient(Color color);
```

### Parameters

| Parameter | Description |
| --- | --- |
| color | Constant color. |

### Description

A single constant color for the entire gradient.

---

## Declaration

```csharp
public ParticleSystem.MinMaxGradient(Gradient gradient);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gradient | A single gradient for evaluating against. |

### Description

Use one gradient when evaluating numbers along this Min-Max Gradient.

---

## Declaration

```csharp
public ParticleSystem.MinMaxGradient(Color min,
Color max);
```

### Parameters

| Parameter | Description |
| --- | --- |
| min | The constant color describing the minimum colors to be evaluated. |
| max | The constant color describing the maximum colors to be evaluated. |

### Description

Randomly select colors based on the interval between the minimum and maximum constants.

---

## Declaration

```csharp
public ParticleSystem.MinMaxGradient(Gradient min,
Gradient max);
```

### Parameters

| Parameter | Description |
| --- | --- |
| min | The gradient describing the minimum colors to be evaluated. |
| max | The gradient describing the maximum colors to be evaluated. |

### Description

Randomly select colors based on the interval between the minimum and maximum gradients.
