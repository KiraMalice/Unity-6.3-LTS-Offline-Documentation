---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Providers.SceneQueryEngineFilterAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Providers.SceneQueryEngineFilterAttribute.html"
source_sha256: 6cad2c0abaf9c623be6ec56216b01ab1adbe886aeef3fba07351c2afa935b2fd
---

# SceneQueryEngineFilterAttribute

class in
UnityEditor.Search.Providers

/

Inherits from:[Search.QueryEngineFilterAttribute](Search.QueryEngineFilterAttribute.md)

## Declaration

```csharp

```

### Description

Custom attribute is used to customize the search engine used by the scene search provider.

This sample shows to use the `SceneQueryEngineFilter` attribute to customize the search engine used by the scene search provider.  
  
The scene search provider allows the user to search for scene objects using custom filters, such as `is:prefab prefab:modified`, etc.  
  
The following example shows how you can add a property filter `lights>=1` to search meshes that are affected but one or more lights.

```csharp
[SceneQueryEngineFilter("lights", new[] { "=", "!=", "<", ">", "<=", ">=" })]
internal static int? MeshRendererAffectedByLightsSceneFilter(GameObject go)
{
    if (!go.TryGetComponent<MeshRenderer>(out var meshRenderer))
        return null;

    if (!meshRenderer.isVisible)
        return null;

    var lightEffectCount = 0;
    var gp = go.transform.position;
    foreach (var light in Object.FindObjectsByType<Light>(FindObjectsSortMode.None))
    {
        if (!light.isActiveAndEnabled)
            continue;

        var lp = light.transform.position;

        var distance = Vector3.Distance(gp, lp);
        if (distance > light.range)
            continue;

        if (light.type == UnityEngine.LightType.Spot)
        {
            var da = Vector3.Dot(light.transform.forward, lp - gp);
            if (da > Mathf.Deg2Rad * light.spotAngle)
                continue;
        }

        lightEffectCount++;
    }

    return lightEffectCount;
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [SceneQueryEngineFilterAttribute](Search.Providers.SceneQueryEngineFilterAttribute-ctor.md) | Create a filter with the corresponding token and supported operators. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [comparisonOptions](Search.QueryEngineFilterAttribute-comparisonOptions.md) | String comparison options. |
| [overridesStringComparison](Search.QueryEngineFilterAttribute-overridesStringComparison.md) | Flag indicating if the filter overrides the global string comparison options. Set to true when the comparisonOptions are used. |
| [paramTransformerFunction](Search.QueryEngineFilterAttribute-paramTransformerFunction.md) | Name of the parameter transformer function to use with this filter. Tag the parameter transformer function with the appropriate ParameterTransformer attribute. |
| [supportedOperators](Search.QueryEngineFilterAttribute-supportedOperators.md) | List of supported operator tokens. Null for all operators. |
| [token](Search.QueryEngineFilterAttribute-token.md) | The identifier of the filter. Typically what precedes the operator in a filter (i.e. "id" in "id>=2"). |
| [useParamTransformer](Search.QueryEngineFilterAttribute-useParamTransformer.md) | Flag indicating if this filter uses a parameter transformer function. Set to true when paramTransformerFunction is used. |
| [useRegularExpressionToken](Search.QueryEngineFilterAttribute-useRegularExpressionToken.md) | Indicates if the filter uses a regular expression token or not. |
