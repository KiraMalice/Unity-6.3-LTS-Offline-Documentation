---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty.DataEquals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty.DataEquals.html"
source_sha256: 115cd788facf56c085c409a86bce055ca8c945b913c39d62bcb5e335b06ea01a
---

# [SerializedProperty](SerializedProperty.md).DataEquals

## Declaration

```csharp
public static bool DataEquals(SerializedProperty x,
SerializedProperty y);
```

### Description

Compares the data for two SerializedProperties. This method ignores paths and SerializedObjects.

```csharp
using System;
using UnityEngine;
using UnityEditor;

public class SerializedPropertyDataEqualsExample : ScriptableObject
{
    [Serializable]
    public struct SomeData
    {
        public string aStringValue;
        public float aFloatValue;
    }

    [Serializable]
    public struct SomeOtherData
    {
        public string anotherStringValue;
        public float anotherFloatValue;
    }

    [SerializeField]
    SomeData someData;
    [SerializeField]
    SomeOtherData[] otherDataArray;

    static bool AreBothPropertiesEquals()
    {
        // Create an instance of the ScriptableObject
        var testObject = ScriptableObject.CreateInstance<SerializedPropertyDataEqualsExample>();
        // Set the first class to some values
        testObject.someData.aStringValue = "ThisValue";
        testObject.someData.aFloatValue = 5.1f;
        // Set the first array entry of the second class to the exact same values
        testObject.otherDataArray = new SomeOtherData[1];
        testObject.otherDataArray[0].anotherStringValue = "ThisValue";
        testObject.otherDataArray[0].anotherFloatValue = 5.1f;

        var serializedObject = new SerializedObject(testObject);
        // Serialized property that refers to data from the first class
        var propertyOne = serializedObject.FindProperty("someData");
        // SerializedProperty that refers to data from the first entry of the second class array
        var propertyTwo = serializedObject.FindProperty("otherDataArray.Array.data[0]");
        // Compare data from each SerializedProperty.
        bool result = SerializedProperty.DataEquals(propertyOne, propertyTwo);

        serializedObject.Dispose();
        DestroyImmediate(testObject);
        return result;
    }

    [MenuItem("Example/SerializedPropertyDataEqualsExample")]
    static void TestMethod()
    {
        Debug.Log("Are properties equals ? " + AreBothPropertiesEquals());
    }
}
```
