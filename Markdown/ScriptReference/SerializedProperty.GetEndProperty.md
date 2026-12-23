---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.GetEndProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.GetEndProperty.html"
source_sha256: 07909494adcaa97f5f3574304a87b72ed624138dbdea1801eca65cb4d6f485ad
---

# [SerializedProperty](SerializedProperty.md).GetEndProperty

## Declaration

```csharp
public SerializedProperty GetEndProperty();
```

## Declaration

```csharp
public SerializedProperty GetEndProperty(bool includeInvisible);
```

### Description

Retrieves the SerializedProperty that defines the end range of this property.

It's the first property that's not a child or grandchild of this property.
The end property can be used to iterate over all children of a property by using [EqualContents](SerializedProperty.EqualContents.md).

```csharp
using UnityEditor;
using UnityEngine;

public class GetEndPropertyExample : ScriptableObject
{
    public Vector2 m_vector2 = new Vector2(1.0f, 2.0f);
    public bool m_bool = false;

    [MenuItem("Example/SerializedProperty GetEndProperty Example")]
    static void Example()
    {
        GetEndPropertyExample obj = ScriptableObject.CreateInstance<GetEndPropertyExample>();
        SerializedObject serializedObject = new SerializedObject(obj);
        SerializedProperty property = serializedObject.FindProperty("m_vector2");

        // Visit the x, y values of the vector, stopping once m_bool is reached
        var endOfChildrenIteration = property.GetEndProperty();
        while (property.NextVisible(true) && !SerializedProperty.EqualContents(property, endOfChildrenIteration))
        {
            Debug.Log(property.propertyPath + " : " + property.floatValue);
        }
    }
}
```
