---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId-operator_EntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId-operator_EntityId.html"
source_sha256: 8d662d6a78f385b982967ee9c0c90de1fab2c3a970a6a6cd28a3ec215dcbc655
---

# [EntityId](EntityId.md).int

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | The `EntityId` to convert. |

### Returns

**int**
The integer representation of the `EntityId`.

### Description

Implicitly converts an `EntityId` to an integer.

This conversion exists for backward compatibility with code that contains object identifiers in integers. The resulting integer is an implementation detail: don't inspect its bits, check its sign, or sort by it.
