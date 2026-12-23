---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject.ApplyModifiedProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject.ApplyModifiedProperties.html"
source_sha256: ae6b7728825c723555d304ade6e070abd6c0344df9a21f4dd694b7a2b4335ba5
---

# [SerializedObject](SerializedObject.md).ApplyModifiedProperties

## Declaration

```csharp
public bool ApplyModifiedProperties();
```

### Returns

**bool**
Returns true if any pending property changes were applied to the target objects of the SerializedObject.

### Description

Apply property modifications.

Each instance of SerializedObject contains a serialized representation of its target objects.
Changes applied via the SerializedProperty API are not reflected back to the target objects until this method is called.
First [Undo](Undo.md) information is recorded, then each target object is brought in sync by loading from the SerializedObject's
local serialized content.  
  
 Additional resources: [Update](SerializedObject.Update.md), [ApplyModifiedPropertiesWithoutUndo](SerializedObject.ApplyModifiedPropertiesWithoutUndo.md)
