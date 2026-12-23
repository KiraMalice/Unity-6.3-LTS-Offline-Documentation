---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/AssetPackagesImport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/AssetPackagesImport.html"
source_sha256: 72e2442f517282ed5368e8e0e6488fd7045dfb9284d06f6a31c8a608bd2987ed
---

# Import local asset packages

You can import locally saved asset packages (`.unitypackage` files) into the Unity Editor for use in your project.

**Note**: For information about using the Package Manager window to import an asset package you purchased or downloaded from the Asset Store, refer to [Download and import an asset package](upm-ui-import.md).

To import a local asset package:

1. Open the project you want to import the asset package into.
2. Go to **Assets** > **Import Package** > **Custom Package**. A file browser appears, prompting you to locate the `.unitypackage` file.
3. In the file browser, select the file you want to import and click **Open**.

   The **Import Unity Package** window displays all the items in the package already selected, ready to install.
4. Deselect any items you don’t want to import and click **Import**. Unity puts the contents of the imported asset package into the `Assets` folder, so that you can access them from your Project window.

## Additional resources

- [Asset packages](AssetPackages.md)
