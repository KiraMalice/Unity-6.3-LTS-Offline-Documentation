---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncInstantiateOperation.IsWaitingForSceneActivation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncInstantiateOperation.IsWaitingForSceneActivation.html"
source_sha256: d4f988554a59775985a074a5ee62102d3e6f132399c9e7ca9382b4d13a9b6972
---

# [AsyncInstantiateOperation](AsyncInstantiateOperation.md).IsWaitingForSceneActivation

## Declaration

```csharp
public bool IsWaitingForSceneActivation();
```

### Returns

**bool**
True if the operation is waits for user to allow the scene activation.

### Description

This property can be true only if allowSceneActivation is set to false, and if the operation has already completed everything needed for object instantiation except for the main thread integrating the objects and calling their Awake methods. Users can set allowSceneActivation to true to trigger the activation or call the Cancel method to cancel instantiation.
