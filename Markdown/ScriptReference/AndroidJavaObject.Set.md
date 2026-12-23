---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.Set.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.Set.html"
source_sha256: 8d9648a3e5044eea0c08130b306fd606db0fc362963262b6eaf58918c3e8e2d3
---

# [AndroidJavaObject](AndroidJavaObject.md).Set

## Declaration

```csharp
public void Set(string fieldName,
FieldType val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldName | The name of the field (e.g. *int counter;* would have fieldName = "counter"). |
| val | The value to assign to the field. It has to match the field type. |

### Description

Set the value of a field in an object (non-static).

The generic parameter determines the field type.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        AndroidJavaObject javaObject = new AndroidJavaObject("android.text.format.Time");
        javaObject.Set<bool>("allDay", true);
    }
}
```

---

## Declaration

```csharp
public void Set(IntPtr fieldID,
FieldType val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldID | The ID of the field to set. |
| val | The value to assign to the field. It has to match the field type. |

### Description

Set the value of a field in an object (non-static).

The generic parameter determines the field type.
