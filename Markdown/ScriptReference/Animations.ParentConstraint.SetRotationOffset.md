---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.SetRotationOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.SetRotationOffset.html"
source_sha256: 9cf94ea29ef885560a7617ad9548ceb6845e939ec56a6646860c49ac3aa1c042
---

# [ParentConstraint](Animations.ParentConstraint.md).SetRotationOffset

## Declaration

```csharp
public void SetRotationOffset(int index,
Vector3 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the constraint source. |
| value | The new rotation offset. |

### Description

Sets the rotation offset associated with a source by index.

Throws InvalidOperationException, if the list of sources is empty. Throws ArgumentOutOfRangeException, if the index is invalid.
