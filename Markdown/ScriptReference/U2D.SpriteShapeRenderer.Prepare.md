---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteShapeRenderer.Prepare.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteShapeRenderer.Prepare.html"
source_sha256: e100fa4d251dad7eaaa056c2f417cf50aa56d285e03ff7f23f74e4a25c30682b
---

# [SpriteShapeRenderer](U2D.SpriteShapeRenderer.md).Prepare

## Declaration

```csharp
public void Prepare(Unity.Jobs.JobHandle handle,
U2D.SpriteShapeParameters shapeParams,
Sprite[] sprites);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | JobHandle for the C# based SpriteShape Generator Job. |
| shapeParams | Sprite Shape generation input params. |
| sprites | Input list of Sprites. |

### Description

Prepare and generate the SpriteShape geometry that will be fed to SpriteShape generator for rendering.
