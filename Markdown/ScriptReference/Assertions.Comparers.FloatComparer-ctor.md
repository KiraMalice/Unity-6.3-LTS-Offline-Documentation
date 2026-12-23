---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Comparers.FloatComparer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Comparers.FloatComparer-ctor.html"
source_sha256: 122c8cd9133a1c1a7c999567483b1415778ce9fdba88330453138f1ed2e81460
---

# FloatComparer Constructor

## Declaration

```csharp
public FloatComparer();
```

## Declaration

```csharp
public FloatComparer(bool relative);
```

## Declaration

```csharp
public FloatComparer(float error);
```

## Declaration

```csharp
public FloatComparer(float error,
bool relative);
```

### Parameters

| Parameter | Description |
| --- | --- |
| relative | Should a relative check be used when comparing values? By default, an absolute check will be used. |
| error | Allowed comparison error. By default, the [FloatComparer.kEpsilon](Assertions.Comparers.FloatComparer-kEpsilon.md) is used. |

### Description

Creates an instance of the comparer.
