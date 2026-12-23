---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorJsonUtility.FromJsonOverwrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorJsonUtility.FromJsonOverwrite.html"
source_sha256: 47c7d4ce7046ff1e15ad4861c34c8af1bea065458a5eb8cc543aad1da09fbbc5
---

# [EditorJsonUtility](EditorJsonUtility.md).FromJsonOverwrite

## Declaration

```csharp
public static void FromJsonOverwrite(string json,
object objectToOverwrite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| json | The JSON representation of the object. |
| objectToOverwrite | The object to overwrite. |

### Description

Overwrite data in an object by reading from its JSON representation.

This is similar to [JsonUtility.FromJsonOverwrite](JsonUtility.FromJsonOverwrite.md), but it supports any engine object.  
  
Note that using this method with a struct may not do what you expect because structs are passed to the method by value and not by reference. This means that instead of the method overwriting your original struct, a boxed copy of the struct is passed into the method and overwritten. You can avoid this by making your own boxed copy of the struct to pass into the method and then copying the values back again after the method returns. See example below.  
  
Even when you do this, Unity’s built-in structs (such as [Vector3](Vector3.md) or [Bounds](Bounds.md)) cannot be directly passed to the method, so you must enclose Unity’s built-in structs inside a wrapper class or struct.

```csharp
using UnityEngine;
using UnityEditor;

[System.Serializable]
struct MyStruct
{
    public int value;
}

public class StructExample : MonoBehaviour
{
    void Start()
    {
        MyStruct myStruct = new MyStruct();
        object boxedStruct = myStruct;
        var json = @"{ ""value"" : 42 }";
        EditorJsonUtility.FromJsonOverwrite(json, boxedStruct);
        myStruct = (MyStruct)boxedStruct;
        Debug.Log("myStruct.value = " + myStruct.value);
    }
}
```
