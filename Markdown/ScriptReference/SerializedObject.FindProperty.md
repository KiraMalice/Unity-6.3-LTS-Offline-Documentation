---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject.FindProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject.FindProperty.html"
source_sha256: b7e3c65363b104b5b062ea1c936987950fce14f6ff1667c341615c94097b69a7
---

# [SerializedObject](SerializedObject.md).FindProperty

## Declaration

```csharp
public SerializedProperty FindProperty(string propertyPath);
```

### Description

Find serialized property by name.

You can use this to find a specific property in the target object.  
  
Additional resources: [GetIterator](SerializedObject.GetIterator.md), [SerializedProperty](SerializedProperty.md).

```csharp
using UnityEngine;
using UnityEditor;

public class MyObject : ScriptableObject
{
    public int myInt = 42;
}

public class SerializedPropertyTest : MonoBehaviour
{
    void Start()
    {
        MyObject obj = ScriptableObject.CreateInstance<MyObject>();
        SerializedObject serializedObject = new UnityEditor.SerializedObject(obj);

        SerializedProperty serializedPropertyMyInt = serializedObject.FindProperty("myInt");

        Debug.Log("myInt " + serializedPropertyMyInt.intValue);
    }
}
```
