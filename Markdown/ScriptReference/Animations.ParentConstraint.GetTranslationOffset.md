---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.GetTranslationOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.GetTranslationOffset.html"
source_sha256: ff8ef55d16ac852fd3020847b7a4f11ec409ec1aae1405a29712347b99e825a3
---

# [ParentConstraint](Animations.ParentConstraint.md).GetTranslationOffset

## Declaration

```csharp
public Vector3 GetTranslationOffset(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the constraint source. |

### Returns

**Vector3**
The translation offset.

### Description

Gets the rotation offset associated with a source by index.

Throws InvalidOperationException, if the list of sources is empty. Throws ArgumentOutOfRangeException, if the index is invalid.
