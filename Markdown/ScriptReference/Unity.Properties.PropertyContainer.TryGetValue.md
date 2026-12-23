---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.TryGetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.TryGetValue.html"
source_sha256: 6a88add691f110c38470395d93b52f7ef011dc1745a7cfc7847ad73c276b7532
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).TryGetValue

## Declaration

```csharp
public static bool TryGetValue(TContainer container,
string name,
out TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property value will be returned. |
| name | The name of the property to get. |
| value | When this method returns, contains the value associated with the specified name, if the property is found. otherwise the default value for the `TValue`. |

### Returns

**bool**
`true` if the value exists for the specified name; otherwise, `false`.

### Description

Gets the value of a property by name.

---

## Declaration

```csharp
public static bool TryGetValue(TContainer container,
ref Unity.Properties.PropertyPath path,
out TValue value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property value will be returned. |
| path | The path of the property to get. |
| value | When this method returns, contains the value associated with the specified path, if the property is found. otherwise the default value for the `TValue`. |

### Returns

**bool**
`true` if the value exists at the specified path; otherwise, `false`.

### Description

Gets the value of a property by path.

---

## Declaration

```csharp
public static bool TryGetValue(ref TContainer container,
ref Unity.Properties.PropertyPath path,
out TValue value,
out Unity.Properties.VisitReturnCode returnCode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container whose property value will be returned. |
| path | The path of the property to get. |
| value | When this method returns, contains the value associated with the specified path, if the property is found. otherwise the default value for the `TValue`. |
| returnCode | When this method returns, contains the return code. |

### Returns

**bool**
`true` if the value exists at the specified path; otherwise, `false`.

### Description

Gets the value of a property by path.
