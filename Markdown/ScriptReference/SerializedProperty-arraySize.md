---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-arraySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-arraySize.html"
source_sha256: 0052ee6d0ed3be13bacc63e578617f424c84309a943b11e33f006f5f0a0e198e
---

# [SerializedProperty](SerializedProperty.md).arraySize

## Declaration

```csharp
public int arraySize;
```

### Description

The number of elements in the array.

If the SerializedObject contains a single object, this property returns the number of elements in the array.  
  
If the SerializedObject contains multiple objects, this property returns the smallest number of elements. This is done so that iteration of the SerializedObject only exposes properties found in all objects.  
  
If there are multiple objects and the smallest array size is larger than [SerializedObject.maxArraySizeForMultiEditing](SerializedObject-maxArraySizeForMultiEditing.md) then this property returns 0 and the elements cannot be retrieved with [SerializedProperty.GetArrayElementAtIndex](SerializedProperty.GetArrayElementAtIndex.md).  
  
Setting this property to a size smaller than the current size discards elements from the end, retaining the existing element content for the remaining elements.
Setting this property to a larger size increases the array size by appending new elements at the end. The values of those new elements are undefined until explicitly assigned some desired content, as demonstrated in the second example below.  
  
Additional resources: [isArray](SerializedProperty-isArray.md), [minArraySize](SerializedProperty-minArraySize.md), [GetArrayElementAtIndex](SerializedProperty.GetArrayElementAtIndex.md), [InsertArrayElementAtIndex](SerializedProperty.InsertArrayElementAtIndex.md), [DeleteArrayElementAtIndex](SerializedProperty.DeleteArrayElementAtIndex.md), [ClearArray](SerializedProperty.ClearArray.md), [SerializedObject.targetObjects](SerializedObject-targetObjects.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class SerializePropertyArraySizeExample : ScriptableObject
{
    public List<string> m_ListOfStrings = new List<string> { "zero", "one", "two" };
    public string m_NotInArray = "blah";

    [MenuItem("Example/SerializedProperty/ArraySize Example")]
    static void ArraySizeExample()
    {
        var scriptableObject = ScriptableObject.CreateInstance<SerializePropertyArraySizeExample>();

        using (var serializedObject = new SerializedObject(scriptableObject))
        {
            var arrayProperty = serializedObject.FindProperty("m_ListOfStrings");
            var arraySize = arrayProperty.arraySize;
            var arrayElement = arrayProperty.GetArrayElementAtIndex(0);

            var concatenated = "Combined array contents: ";
            for (int i = 0; i < arraySize; i++, arrayElement.Next(false))
            {
                concatenated += arrayElement.stringValue + " ";
            }
            Debug.Log(concatenated);
        }
    }
}
```

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class SerializePropertyArrayResizeExample : ScriptableObject
{
    public List<string> m_ListOfStrings;

    [MenuItem("Example/SerializedProperty/ArraySize Example 2")]
    static void MenuCallback()
    {
        var scriptableObject = ScriptableObject.CreateInstance<SerializePropertyArrayResizeExample>();

        using (var serializedObject = new SerializedObject(scriptableObject))
        {
            var arrayProperty = serializedObject.FindProperty("m_ListOfStrings");

            // Allocate an initial size of the array
            arrayProperty.arraySize = 2;

            // Set the desired initial content for the new elements
            arrayProperty.GetArrayElementAtIndex(0).stringValue = "zero";
            arrayProperty.GetArrayElementAtIndex(1).stringValue = "one";

            // Append another element
            arrayProperty.arraySize++;
            arrayProperty.GetArrayElementAtIndex(arrayProperty.arraySize - 1).stringValue = "two";

            serializedObject.ApplyModifiedProperties();
            Debug.Log("Combined array contents: " + string.Join(" ", scriptableObject.m_ListOfStrings));
        }
    }
}
```
