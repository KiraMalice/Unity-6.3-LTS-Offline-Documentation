---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.GetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.GetValue.html"
source_sha256: 1397e7ab60778c24b75a67ba78dba3dac350e9bc26265f1fa18cdf002b4d7933
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).GetValue

## Declaration

```csharp
public static TValue GetValue(TContainer container,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property value will be returned. |
| name | The name of the property to get. |

### Returns

**TValue**
The value for the specified name.

### Description

Gets the value of a property by name.

---

## Declaration

```csharp
public static TValue GetValue(TContainer container,
ref Unity.Properties.PropertyPath path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property value will be returned. |
| path | The path of the property to get. |

### Returns

**TValue**
The value at the specified path.

### Description

Gets the value of a property by path.
