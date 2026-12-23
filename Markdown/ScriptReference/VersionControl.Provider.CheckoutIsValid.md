---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.CheckoutIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.CheckoutIsValid.html"
source_sha256: 8a7467928831205aae4c9a4c47c5988b17bf31954bf292017ac927e5cec408ca
---

# [Provider](VersionControl.Provider.md).CheckoutIsValid

## Declaration

```csharp
public static bool CheckoutIsValid(VersionControl.AssetList assets);
```

## Declaration

```csharp
public static bool CheckoutIsValid(VersionControl.Asset asset);
```

## Declaration

```csharp
public static bool CheckoutIsValid(VersionControl.AssetList assets,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static bool CheckoutIsValid(VersionControl.Asset asset,
VersionControl.CheckoutMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets. |
| asset | Single asset. |
| mode | Specify to check only asset files, meta files or both. |

### Description

Given an asset or a list of assets this function returns true if [Provider.Checkout](VersionControl.Provider.Checkout.md) is a valid task to perform on at least one of the given assets.

The [CheckoutMode](VersionControl.CheckoutMode.md) option can be used to narrow down the asset list to a specific type. For example: to only check whether meta files can be checked out and to ignore their asset file states, the [CheckoutMode.Meta](VersionControl.CheckoutMode.Meta.md) must be used.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/CheckoutIsValid")]
    public static void ExampleCheckoutIsValid()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs.meta"));
        Debug.Log(Provider.CheckoutIsValid(assets, CheckoutMode.Meta));
    }
}
```

The code above will check the "ExampleAsset.cs" meta file and return true to the console if It can be checked out.
