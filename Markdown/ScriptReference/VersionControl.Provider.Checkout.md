---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Checkout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Checkout.html"
source_sha256: 24e798bd56d5916c06c03e590f95ec3d5149dee65bcd4a973020ff17f2808efb
---

# [Provider](VersionControl.Provider.md).Checkout

## Declaration

```csharp
public static VersionControl.Task Checkout(VersionControl.Asset asset,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(VersionControl.Asset asset,
VersionControl.CheckoutMode mode,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(VersionControl.AssetList assets,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(VersionControl.AssetList assets,
VersionControl.CheckoutMode mode,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(string asset,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(string asset,
VersionControl.CheckoutMode mode,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(string[] assets,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(string[] assets,
VersionControl.CheckoutMode mode,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(Object asset,
VersionControl.CheckoutMode mode,
VersionControl.ChangeSet changeset);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(Object asset,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(Object[] assets,
VersionControl.CheckoutMode mode);
```

## Declaration

```csharp
public static VersionControl.Task Checkout(Object[] assets,
VersionControl.CheckoutMode mode,
VersionControl.ChangeSet changeset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | List of assets to checkout. |
| asset | Asset to checkout. |
| mode | Tell the Provider to checkout just the asset file, the .meta file or both. |
| changeset | Tell the Provider to checkout the assets to a specific changeset. |

### Description

Checkout an asset or a list of assets from the version control system.

Some version control systems like Perforce or Plastic SCM require an asset to be checked out before it can be edited.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/Checkout")]
    public static void ExampleCheckout()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/ExampleAsset.cs"));
        ChangeSet changeset = new ChangeSet("Description", "1111");
        Task t = Provider.Checkout(assets, CheckoutMode.Both, changeset);
        t.Wait();
    }
}
```

The code above will checkout the "ExampleAsset.cs" asset and move it to a changeset with an ID of "1111".
