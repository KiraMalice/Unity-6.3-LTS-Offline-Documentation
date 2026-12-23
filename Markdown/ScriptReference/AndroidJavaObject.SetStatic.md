---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.SetStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.SetStatic.html"
source_sha256: a983188c803306f4b2908fa28779c903cea547e4e713d9591be8662d2e84d5d7
---

# [AndroidJavaObject](AndroidJavaObject.md).SetStatic

## Declaration

```csharp
public void SetStatic(string fieldName,
FieldType val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldName | The name of the field (e.g. *int counter;* would have fieldName = "counter"). |
| val | The value to assign to the field. It has to match the field type. |

### Description

Set the value of a static field in an object type.

The generic parameter determines the field type.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Create an object of user provided class org.example.StaticFields,
    // and set the value of field 'globalName'.
    void Start()
    {
        AndroidJavaObject javaObject = new AndroidJavaObject("org.example.StaticFields");
        javaObject.Set<string>("globalName", "this_is_the_name");
    }
}
```

---

## Declaration

```csharp
public void SetStatic(IntPtr fieldID,
FieldType val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldID | The ID of the field to set. |
| val | The value to assign to the field. It has to match the field type. |

### Description

Set the value of a static field in an object type.

The generic parameter determines the field type.
