---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.SetBindPoses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.SetBindPoses.html"
source_sha256: 98d76beb75ac17a9351f2d7aa653d7e2518f0bc17b66be2de3632535e0714617
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).SetBindPoses

## Declaration

```csharp
public static void SetBindPoses(Sprite sprite,
NativeArray<Matrix4x4> src);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The list of bind poses for this Sprite. The array must be disposed of by the caller. |

### Description

Sets the bind poses for this Sprite.

This is usually called as part of the Sprite's post process to imbue it with bind pose data.
