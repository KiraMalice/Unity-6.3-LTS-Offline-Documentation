---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.ToObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.ToObject.html"
source_sha256: 45c84c6de1eadcbd2fb89d1b0a1f8fb55e9f28e77b0f37c7dceed555bd8c2f71
---

# [SearchItem](Search.SearchItem.md).ToObject

## Declaration

```csharp
public Object ToObject();
```

## Declaration

```csharp
public Object ToObject(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Used to validate if the object is assignable to Type. |

### Returns

**Object**
Returns a Unity Object or null if there is none.

### Description

Returns any valid Unity Object held by the search item.

See [SearchProvider.toObject](Search.SearchProvider-toObject.md) more information on what it means to convert a SearchItem to a UnityEngine.Object.

---

## Declaration

```csharp
public T ToObject();
```

### Returns

**T**
Used to validate if the object is assignable to T.

### Description

Returns any valid Unity Object held by the search item.
