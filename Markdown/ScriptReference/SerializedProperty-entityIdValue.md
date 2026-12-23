---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-entityIdValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-entityIdValue.html"
source_sha256: d42a30b0bf224c80b6fb336c1bcecc721449b83a590ea1c35d07aee8eca5ac17
---

# [SerializedProperty](SerializedProperty.md).entityIdValue

## Declaration

```csharp
public EntityId entityIdValue;
```

### Description

Value of an EntityId property.

Contains a valid value when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.EntityId](SerializedPropertyType.EntityId.md).  
  
 Additional resources: [intValue](SerializedProperty-intValue.md), [uintValue](SerializedProperty-uintValue.md), [longValue](SerializedProperty-longValue.md), [propertyType](SerializedProperty-propertyType.md), [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md).

```csharp
using System;
using UnityEditor;
using UnityEngine;

public class EntityIdTypeExample : ScriptableObject
{
    public EntityId m_EntityId = EntityId.None;

    [MenuItem("Example/SerializedProperty EntityId Access APIs")]
    static void TestMethod()
    {
        // This example demonstrates how to access an EntityId via SerializedProperty

        EntityIdTypeExample obj = ScriptableObject.CreateInstance<EntityIdTypeExample>();
        SerializedObject sObj = new SerializedObject(obj);

        Debug.Log($"m_EntityId  : {sObj.FindProperty("m_EntityId").entityIdValue}");
    }
}
```
