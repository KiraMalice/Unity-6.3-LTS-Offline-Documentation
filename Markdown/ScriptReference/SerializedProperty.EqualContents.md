---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.EqualContents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.EqualContents.html"
source_sha256: ac548d72d143dace6928aeded4906774888c6bf4c0df09adffd082061c9e3392
---

# [SerializedProperty](SerializedProperty.md).EqualContents

## Declaration

```csharp
public static bool EqualContents(SerializedProperty x,
SerializedProperty y);
```

### Description

See if contained serialized properties are equal.

```csharp
using UnityEditor;
using UnityEngine;

public class EqualContentsExample : ScriptableObject
{
    public int m_A = 4;
    public int m_B = 4;

    [MenuItem("Example/SerializedProperty EqualContents Example")]
    static void Example()
    {
        EqualContentsExample obj = ScriptableObject.CreateInstance<EqualContentsExample>();
        SerializedObject serializedObject = new SerializedObject(obj);

        SerializedProperty propertyA = serializedObject.FindProperty("m_A");
        SerializedProperty propertyB = serializedObject.FindProperty("m_B");

        // False because pointing to different properties
        Debug.Log("EqualContents : " + SerializedProperty.EqualContents(propertyA, propertyB));

        // True because both have value 4
        Debug.Log("DataEquals : " + SerializedProperty.DataEquals(propertyA, propertyB));
    }
}
```
