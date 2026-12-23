---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngineFilterAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngineFilterAttribute-ctor.html"
source_sha256: ae0c6a7c3f197c2ab592fdf637f5ee5ffef12bf4e192b8152a2cac45040d9023
---

# QueryEngineFilterAttribute Constructor

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
string[] supportedOperators);
```

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
stringComparison options,
string[] supportedOperators);
```

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
string paramTransformerFunction,
string[] supportedOperators);
```

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
string paramTransformerFunction,
stringComparison options,
string[] supportedOperators);
```

### Parameters

| Parameter | Description |
| --- | --- |
| token | The identifier of the filter. Typically what precedes the operator in a filter (for example, "id" in "id>=2"). |
| supportedOperators | List of supported operator tokens. This list contains the supported operator tokens. Use null or an empty list to indicate that all operators are supported. |
| options | String comparison options. |
| paramTransformerFunction | Name of the parameter transformer function to use with this filter. Tag the parameter transformer function with the appropriate ParameterTransformer attribute. |

### Description

Create a filter with the corresponding token and supported operators.

---

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
bool useRegularExpression,
string[] supportedOperators);
```

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
bool useRegularExpression,
stringComparison options,
string[] supportedOperators);
```

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
bool useRegularExpression,
string paramTransformerFunction,
string[] supportedOperators);
```

## Declaration

```csharp
public QueryEngineFilterAttribute(string token,
bool useRegularExpression,
string paramTransformerFunction,
stringComparison options,
string[] supportedOperators);
```

### Parameters

| Parameter | Description |
| --- | --- |
| token | The identifier of the filter or regular expression that matches the filters. Typically what precedes the operator in a filter (for example, "id" in "id>=2"). |
| useRegularExpression | Set this flag to true if the token is a regular expression. |
| supportedOperators | List of supported operator tokens. This list contains the supported operator tokens. Use null or an empty list to indicate that all operators are supported. |
| options | String comparison options. |
| paramTransformerFunction | Name of the parameter transformer function to use with this filter. Tag the parameter transformer function with the appropriate ParameterTransformer attribute. |

### Description

Create a filter with the corresponding token and supported operators.

This constructor allows custom filters with regular expressions to be registered with an attribute.

```csharp
// Define a regular expression filter for the property "property".
[MyObjectFilter("#([\\w.]+)", true)]
static Property FilterProperty(MyObjectType myObj, string filterMatch)
{
    if (myObj.property.name == filterMatch)
        return myObj.property;
    return Property.invalid;
}
```
