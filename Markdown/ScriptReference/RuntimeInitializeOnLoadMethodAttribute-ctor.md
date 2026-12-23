---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeInitializeOnLoadMethodAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeInitializeOnLoadMethodAttribute-ctor.html"
source_sha256: 99458adc95370943c1efa0d9bc5d106bf167fb0b78316610366242c9c0373f47
---

# RuntimeInitializeOnLoadMethodAttribute Constructor

## Declaration

```csharp
public RuntimeInitializeOnLoadMethodAttribute();
```

## Declaration

```csharp
public RuntimeInitializeOnLoadMethodAttribute(RuntimeInitializeLoadType loadType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| loadType | Specifies when the callback is invoked during the start up of the runtime. |

### Description

Use the [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md) to control when the callback is invoked.

Additional resources: [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md), [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md).
