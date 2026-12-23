---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId-operator_int.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId-operator_int.html"
source_sha256: fa9d5387f84bf1f452dc32331bbb74ee3eccbdb0a9c75e99bf2c218c0c52a157
---

# [EntityId](EntityId.md).EntityId

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| intValue | The integer value to convert. |

### Returns

**EntityId**
An `EntityId` representing the specified integer value.

### Description

Implicitly converts an integer to an `EntityId`.

This conversion exists for backward compatibility with code that contains object identifiers in integers. Use `EntityId` values directly where possible.
