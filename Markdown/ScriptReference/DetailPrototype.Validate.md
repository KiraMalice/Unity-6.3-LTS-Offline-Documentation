---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailPrototype.Validate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailPrototype.Validate.html"
source_sha256: 624c57d1746aba2a119758390a54116525097eec2a6d5654ffd2da2cb40e7f97
---

# [DetailPrototype](DetailPrototype.md).Validate

## Declaration

```csharp
public bool Validate();
```

## Declaration

```csharp
public bool Validate(out string errorMessage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| errorMessage | Returns a message that indicates the cause of failed validation. |

### Description

Returns `true` if the detail prototype is valid and the Terrain can accept it.
