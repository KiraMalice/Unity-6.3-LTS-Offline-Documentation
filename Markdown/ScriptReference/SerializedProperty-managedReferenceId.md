---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-managedReferenceId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-managedReferenceId.html"
source_sha256: 0107e7dd493f6080ec8afe9fe621e8576d36f273bbc77c84c6a876d7409e3bb1
---

# [SerializedProperty](SerializedProperty.md).managedReferenceId

## Declaration

```csharp
public long managedReferenceId;
```

### Description

Id associated with a managed reference.

Available when [propertyType](SerializedProperty-propertyType.md) is [SerializedPropertyType.ManagedReference](SerializedPropertyType.ManagedReference.md). If the reference is null then the Id is SerializeUtility.RefIdNull.  
  
 Additional resources: [SerializeReference](SerializeReference.md), [managedReferenceValue](SerializedProperty-managedReferenceValue.md), [ManagedReferenceUtility.GetManagedReferenceIdForObject](Serialization.ManagedReferenceUtility.GetManagedReferenceIdForObject.md).

```csharp
using System;
using UnityEditor;
using UnityEngine;

public class SerializedPropertyManagedReferenceIdExample : ScriptableObject
{
    [Serializable]
    public class Item
    {
        public int m_data = 1;
    }

    [SerializeReference]
    public Item m_Item;

    [SerializeReference]
    public Item m_Item2;

    [MenuItem("Example/SerializedProperty ManagedReferenceId Example")]
    static void TestMethod1()
    {
        var scriptableObject = ScriptableObject.CreateInstance<SerializedPropertyManagedReferenceIdExample>();
        scriptableObject.m_Item = new Item();

        using (var serializedObject = new SerializedObject(scriptableObject))
        {
            var itemProperty = serializedObject.FindProperty("m_Item");
            var item2Property = serializedObject.FindProperty("m_Item2");

            // Set m_Item2 to point to the same object as m_Item
            // Note: managedReferenceValue could also be used here, for the same result
            item2Property.managedReferenceId = itemProperty.managedReferenceId;

            serializedObject.ApplyModifiedProperties();
        }

        // Check the results back on the live object

        //Will print "Value of m_Item2.m_data: 1"
        Debug.Log("Value of m_Item2.m_data: " + scriptableObject.m_Item2.m_data);

        // Prove that both fields point to the same object
        scriptableObject.m_Item.m_data = 2;

        //Will print "Value of m_Item2.m_data: 2"
        Debug.Log("Value of m_Item2.m_data: " + scriptableObject.m_Item2.m_data);
    }
}
```
