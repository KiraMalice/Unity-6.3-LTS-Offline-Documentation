---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.GetStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.GetStatic.html"
source_sha256: 361f1c557c7ea8801a5ff6b4e9a2e6a7020780f8e83db1ea7dcb53a08950be66
---

# [AndroidJavaObject](AndroidJavaObject.md).GetStatic

## Declaration

```csharp
public FieldType GetStatic(string fieldName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldName | The name of the field (e.g. <i>int counter;</i> would have fieldName = "counter"). |

### Description

Get the value of a static field in an object type.

The generic parameter determines the field type.

---

## Declaration

```csharp
public FieldType GetStatic(IntPtr fieldID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldID | The ID of the field to get. |

### Description

Get the value of a static field in an object type.

The generic parameter determines the field type.
