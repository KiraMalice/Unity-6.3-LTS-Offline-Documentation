---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-arrayElementType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-arrayElementType.html"
source_sha256: 66f08f2df6224fd55cbba224eeec3c5d48ba90150736d8b6ae7a5064c24dc810
---

# [SerializedProperty](SerializedProperty.md).arrayElementType

## Declaration

```csharp
public string arrayElementType;
```

### Description

Type name of the element in an array property. (Read Only)

Returns the C# type name of the element in an array property. In the case of [SerializedPropertyType.ObjectReference](SerializedPropertyType.ObjectReference.md) and other internal values of SerializedPropertyType, the internal serialization type name is returned.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class SerializePropertyArrayElementTypeExample : ScriptableObject
{
    // Various kinds of lists/arrays
    public List<string> m_strings;
    public int[] m_ints;
    public List<Vector3> m_vectors;
    public GameObject[] m_gameObjects;

    [MenuItem("Example/SerializedProperty arrayElementType Example")]
    static void ArrayElementTypeExample()
    {
        var scriptableObject = ScriptableObject.CreateInstance<SerializePropertyArrayElementTypeExample>();

        using (var serializedObject = new SerializedObject(scriptableObject))
        {
            LogType(serializedObject, "m_strings");
            LogType(serializedObject, "m_ints");
            LogType(serializedObject, "m_vectors");
            LogType(serializedObject, "m_gameObjects");
        }
    }

    static void LogType(SerializedObject serializedObject, string arrayFieldName)
    {
        var arrayType = serializedObject.FindProperty(arrayFieldName).arrayElementType;
        Debug.Log($"{arrayFieldName} array type: {arrayType}");
    }
}
```
