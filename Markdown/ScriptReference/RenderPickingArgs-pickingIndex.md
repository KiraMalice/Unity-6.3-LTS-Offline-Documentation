---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingArgs-pickingIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingArgs-pickingIndex.html"
source_sha256: 423bf29f4732a4f2e955be1de05d6fa491794d98518818ff1f3cd0ef9e6ba04b
---

# [RenderPickingArgs](RenderPickingArgs.md).pickingIndex

## Declaration

```csharp
public int pickingIndex;
```

### Description

Specifies the picking index value that the first pickable object uses to write to the picking render texture.

The picking index must be encoded to a [Vector4](Vector4.md) `selectionId` value that uses [HandleUtility.EncodeSelectionId](HandleUtility.EncodeSelectionId.md), and output from the shader. If you are rendering more than one pickable object in the callback, increment the `pickingIndex` for every additional object.  
  
Additional resources: [HandleUtility.EncodeSelectionId](HandleUtility.EncodeSelectionId.md).
