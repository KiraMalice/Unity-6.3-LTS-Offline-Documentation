---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.SetTranslationOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.SetTranslationOffset.html"
source_sha256: f692f276128bd6ab1124c9068a7c73599455d64df3d6f96b09f0cfe1136cf7fa
---

# [ParentConstraint](Animations.ParentConstraint.md).SetTranslationOffset

## Declaration

```csharp
public void SetTranslationOffset(int index,
Vector3 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the constraint source. |
| value | The new translation offset. |

### Description

Sets the translation offset associated with a source by index.

Throws InvalidOperationException, if the list of sources is empty. Throws ArgumentOutOfRangeException, if the index is invalid.
