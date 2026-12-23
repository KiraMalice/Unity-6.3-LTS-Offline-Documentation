---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IExposedPropertyTable.GetReferenceValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IExposedPropertyTable.GetReferenceValue.html"
source_sha256: 45cff2dbd52b4ba7f07a7d055efc3507e90194c290cf93040387790e1b37b4bf
---

# [IExposedPropertyTable](IExposedPropertyTable.md).GetReferenceValue

## Declaration

```csharp
public Object GetReferenceValue(PropertyName id,
out bool idValid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Identifier of the ExposedReference. |
| idValid | Is the identifier valid? |

### Returns

**Object**
The value stored in the table.

### Description

Retrieves a value for the given identifier.
