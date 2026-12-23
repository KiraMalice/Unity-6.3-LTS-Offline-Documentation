---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Providers.SceneQueryEngineParameterTransformerAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Providers.SceneQueryEngineParameterTransformerAttribute.html"
source_sha256: ca4f866a4a7edddecf5e63e7476a6142dcb1bea0eaa61ef5144dd968a2d9106a
---

# SceneQueryEngineParameterTransformerAttribute

class in
UnityEditor.Search.Providers

/

Inherits from:[Search.QueryEngineParameterTransformerAttribute](Search.QueryEngineParameterTransformerAttribute.md)

## Declaration

```csharp

```

### Description

Attribute class that defines a custom parameter transformer function applied for a query running in a scene provider defined by a scene custom filter using [SceneQueryEngineFilterAttribute](Search.Providers.SceneQueryEngineFilterAttribute.md).

```csharp
[SceneQueryEngineParameterTransformer]
static Vector3 DistanceParamHandler(string param)
{
    if (param == "selection")
    {
        var centerPoint = Selection.gameObjects.Select(go => go.transform.position).Aggregate((v1, v2) => v1 + v2);
        centerPoint /= Selection.gameObjects.Length;
        return centerPoint;
    }

    if (param.StartsWith("[") && param.EndsWith("]"))
    {
        param = param.Trim('[', ']');
        var vectorTokens = param.Split(',');
        var vectorValues = vectorTokens.Select(token => float.Parse(token, CultureInfo.InvariantCulture.NumberFormat)).ToList();
        while (vectorValues.Count < 3)
            vectorValues.Add(0f);
        return new Vector3(vectorValues[0], vectorValues[1], vectorValues[2]);
    }

    var obj = GameObject.Find(param);
    if (!obj)
        return Vector3.zero;
    return obj.transform.position;
}
```

Used with

```csharp
[SceneQueryEngineFilter("dist", "DistanceParamHandler", new[] {"=", "!=", "<", ">", "<=", ">="})]
static float DistanceHandler(GameObject go, Vector3 p)
{
    return (go.transform.position - p).magnitude;
}
```

### Inherited Members
