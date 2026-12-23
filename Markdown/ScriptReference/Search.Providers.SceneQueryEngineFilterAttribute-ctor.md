---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Providers.SceneQueryEngineFilterAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Providers.SceneQueryEngineFilterAttribute-ctor.html"
source_sha256: 126937ad1951ea15df9012789d8c4b6c7546568c192535aef75a9f0cf90953e8
---

# SceneQueryEngineFilterAttribute Constructor

## Declaration

```csharp
public SceneQueryEngineFilterAttribute(string token,
string[] supportedOperators);
```

## Declaration

```csharp
public SceneQueryEngineFilterAttribute(string token,
stringComparison options,
string[] supportedOperators);
```

## Declaration

```csharp
public SceneQueryEngineFilterAttribute(string token,
string paramTransformerFunction,
string[] supportedOperators);
```

## Declaration

```csharp
public SceneQueryEngineFilterAttribute(string token,
string paramTransformerFunction,
stringComparison options,
string[] supportedOperators);
```

### Parameters

| Parameter | Description |
| --- | --- |
| token | The identifier of the filter. Typically what precedes the operator in a filter (i.e. "id" in "id>=2"). |
| supportedOperators | List of supported operator tokens. Null for all operators. |
| options | String comparison options. |
| paramTransformerFunction | Name of the parameter transformer function to use with this filter. Tag the parameter transformer function with the appropriate ParameterTransformer attribute. See [SceneQueryEngineParameterTransformer](Search.Providers.SceneQueryEngineParameterTransformerAttribute.md) for more information. |

### Description

Create a filter with the corresponding token and supported operators.

The following example adds a new filter function `dist` that returns the distance between an object and a point. This filter needs a parameter [transformer](Search.Providers.SceneQueryEngineParameterTransformerAttribute.md) to transform the text into a point. Also, it doesn't support the operator "contains" (`:`).

```csharp
[SceneQueryEngineFilter("dist", "DistanceParamHandler", new[] {"=", "!=", "<", ">", "<=", ">="})]
static float DistanceHandler(GameObject go, Vector3 p)
{
    return (go.transform.position - p).magnitude;
}
```
