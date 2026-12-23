---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId.ToString.html"
source_sha256: 129a2f6467e7199823aabff5c8cca3a9e53fd8e5063e08e63a59c32997a704c0
---

# [EntityId](EntityId.md).ToString

## Declaration

```csharp
public string ToString();
```

### Returns

**string**
A string that represents this EntityId.

### Description

Returns a string representation of this EntityId.

The string representation is for display and debugging only. Don't store it, parse it, or use it as a serialization format.

---

## Declaration

```csharp
public string ToString(string format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A format string. |

### Returns

**string**
A formatted string that represents this EntityId.

### Description

Returns a formatted string representation of this EntityId.

The string representation is for display and debugging only. Don't store it, parse it, or use it as a serialization format.
