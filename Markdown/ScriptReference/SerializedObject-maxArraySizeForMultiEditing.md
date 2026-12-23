---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject-maxArraySizeForMultiEditing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject-maxArraySizeForMultiEditing.html"
source_sha256: 7877e224b37478217d277582e8646ffb3ecd2340615b6afb42a51ac40ba36ae5
---

# [SerializedObject](SerializedObject.md).maxArraySizeForMultiEditing

## Declaration

```csharp
public int maxArraySizeForMultiEditing;
```

### Description

Defines the maximum size beyond which arrays cannot be edited when multiple objects are selected.

This value controls the maximum array size that you can edit during multiple-object-editing in the Inspector.  
  
When you select two or more GameObjects and the minimum array size for a property is larger than this value, the Inspector shows an empty array and [SerializedProperty.arraySize](SerializedProperty-arraySize.md) returns 0. In that case, [SerializedProperty.minArraySize](SerializedProperty-minArraySize.md) exposes the actual minimum size.  
  
As a compromise between performance and utility, the default array size is 64.  
  
If your serialized object typically has arrays larger than this, you can set this value to a higher number to allow multi-editing on those arrays. Please be aware that setting too high a value might affect Inspector performance when editing large arrays or a large number of objects.
