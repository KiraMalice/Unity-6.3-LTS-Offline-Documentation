---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.FindPropertyRelative.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.FindPropertyRelative.html"
source_sha256: 3870b1262510e7ebf5a57a7c485acb6fd591a8464c015aca6453807b23d40f0b
---

# [SerializedProperty](SerializedProperty.md).FindPropertyRelative

## Declaration

```csharp
public SerializedProperty FindPropertyRelative(string relativePropertyPath);
```

### Description

Retrieves the SerializedProperty at a relative path to the current property.

When the SerializedProperty references a compound type, such as a struct, class or array, then this method can be used to lookup a child property by name.

```csharp
using UnityEngine;
using UnityEditor;

public class SerializePropertyFindPropertyRelative : ScriptableObject
{
    [System.Serializable]
    public struct NestedData
    {
        public int x;
        public int y;
    };
    public NestedData m_data;

    [MenuItem("Example/SerializedProperty FindPropertyRelative Example")]
    static void FindPropertyRelativeExample()
    {
        var scriptableObject = ScriptableObject.CreateInstance<SerializePropertyFindPropertyRelative>();

        // Change the values of the struct using SerializedObject
        using (var serializedObject = new SerializedObject(scriptableObject))
        {
            var data = serializedObject.FindProperty("m_data");

            SerializedProperty x = data.FindPropertyRelative("x");
            x.intValue = 1;

            SerializedProperty y = data.FindPropertyRelative("y");
            y.intValue = 2;

            serializedObject.ApplyModifiedProperties();
        }

        Debug.Log($"Value of data after update: {scriptableObject.m_data.x}, {scriptableObject.m_data.y}");
    }
}
```
