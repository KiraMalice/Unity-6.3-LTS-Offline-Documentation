---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.Play.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.Play.html"
source_sha256: 0486dcb4a8f930e2104fc194a8281015cfc9e9a1bd69b7204309d1ffdef1f261
---

# [VisualEffect](VFX.VisualEffect.md).Play

## Declaration

```csharp
public void Play(VFX.VFXEventAttribute eventAttribute);
```

## Declaration

```csharp
public void Play();
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventAttribute | Can be null or a VFXEventAttribute. To create a VFXEventAttribute, use [VisualEffect.CreateVFXEventAttribute](VFX.VisualEffect.CreateVFXEventAttribute.md). |

### Description

Use this method to send a play event to every Spawn system.

This call is equivalent to [VisualEffect.SendEvent](VFX.VisualEffect.SendEvent.md)("OnPlay");
