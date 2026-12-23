---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation-additiveReferencePoseFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation-additiveReferencePoseFrame.html"
source_sha256: 23e1f103e212fd09e7bd5d9e79dff9de501d60ef7e48d7d48326fc3cadfe64b9
---

# [ModelImporterClipAnimation](ModelImporterClipAnimation.md).additiveReferencePoseFrame

## Declaration

```csharp
public float additiveReferencePoseFrame;
```

### Description

The additive reference pose frame.

The allow frame range is defines by the imported take time which mean that the reference pose frame could be lower than [firstFrame](ModelImporterClipAnimation-firstFrame.md) or greater than [lastFrame](ModelImporterClipAnimation-lastFrame.md) time range.  
If you want to use another animation clip to define your reference pose you need to use [AnimationUtility.SetAdditiveReferencePose](AnimationUtility.SetAdditiveReferencePose.md).
