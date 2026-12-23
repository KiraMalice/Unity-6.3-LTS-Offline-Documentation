---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.Stop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.Stop.html"
source_sha256: 4c6e5ad80c8baf8d81e7a6506532c37c1a15acd8cf671aebb2fb1ee050156ada
---

# [VisualEffect](VFX.VisualEffect.md).Stop

## Declaration

```csharp
public void Stop();
```

## Declaration

```csharp
public void Stop(VFX.VFXEventAttribute eventAttribute);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventAttribute | Can be null or a VFXEventAttribute. To create a VFXEventAttribute, use [VisualEffect.CreateVFXEventAttribute](VFX.VisualEffect.CreateVFXEventAttribute.md). |

### Description

Use this method to send a stop event to all Spawn systems.

Equivalent to SendEvent("OnStop").
