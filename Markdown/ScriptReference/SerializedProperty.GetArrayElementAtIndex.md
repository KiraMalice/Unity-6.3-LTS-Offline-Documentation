---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.GetArrayElementAtIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.GetArrayElementAtIndex.html"
source_sha256: a501d5f05fcdb7eac6ef129851ac137f00c2af87b2765226eaac7949c9fa3354
---

# [SerializedProperty](SerializedProperty.md).GetArrayElementAtIndex

## Declaration

```csharp
public SerializedProperty GetArrayElementAtIndex(int index);
```

### Description

Returns the element at the specified index in the array.

Additional resources: [isArray](SerializedProperty-isArray.md), [arraySize](SerializedProperty-arraySize.md), [Next](SerializedProperty.Next.md).

```csharp
using UnityEditor;
using UnityEngine;

public class ArrayExample : ScriptableObject
{
    public int[] m_data;

    [MenuItem("Example/SerializedProperty GetArrayElementAtIndex Example")]
    static void Example()
    {
        ArrayExample obj = ScriptableObject.CreateInstance<ArrayExample>();
        obj.m_data = new int[] { 3, 2, 1 };

        SerializedObject serializedObject = new SerializedObject(obj);
        SerializedProperty property = serializedObject.FindProperty("m_data");

        for (int i = 0; i < property.arraySize; i++)
        {
            SerializedProperty element = property.GetArrayElementAtIndex(i);

            //Will print
            //m_data.Array.data[0] : 3
            //m_data.Array.data[1] : 2
            //m_data.Array.data[2] : 1
            Debug.Log(element.propertyPath + " : " + element.intValue);
        }
    }
}
```
