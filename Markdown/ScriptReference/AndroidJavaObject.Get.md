---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.Get.html"
source_sha256: 2eddfdc0cace0d28c8165ac6f55c93706cccb893934319d970c8e3a7e442d3f1
---

# [AndroidJavaObject](AndroidJavaObject.md).Get

## Declaration

```csharp
public FieldType Get(string fieldName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldName | The name of the field (e.g. *int counter;* would have fieldName = "counter"). |

### Description

Get the value of a field in an object (non-static).

The generic parameter determines the field type.

---

## Declaration

```csharp
public FieldType Get(IntPtr fieldID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldID | The ID of the field to get. |

### Description

Get the value of a field in an object (non-static).

The generic parameter determines the field type.
