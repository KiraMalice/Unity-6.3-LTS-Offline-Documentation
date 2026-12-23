---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/fs-details.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/fs-details.html"
source_sha256: ae8056067ec4398503effab79276d0ca202c919d879e98b1fb873832cf12cd9b
---

# Details panel reference (feature sets)

In the Package Manager window, when you select a [feature set](FeatureSets.md) from the list panel, the details panel on the right displays details for the selected feature set. The details panel presents the contents of the feature set as a kind of miniature Package Manager window:

![For a feature set, the details panel shows a brief description, a link to the QuickStart guide, and a list of included packages](../../uploads/Main/fs-details.png)


For a feature set, the details panel shows a brief description, a link to the QuickStart guide, and a list of included packages

**(A)** Select a feature set from the [list panel](upm-ui-list.md) to view its information in the details panel.

**(B)** The display name of the feature set.

**(C)** Open the **QuickStart** guide to learn how to use this set of packages together.

**(D)** Select **Install** to install the feature set, or select **Remove** to uninstall it. The available button depends on whether the feature set is currently installed.

**(E)** Select the **Details** tab (not pictured) to view a description of the feature set and its technical name.

**(F)** Select the **Packages Included** tab to view the following information:

1. The list of included packages.
2. The details of the selected package. The information shown includes the display name of the package, the recommended or installed version for the feature set, and its description.
3. A shortcut to load the selected package in the Package Manager window. Selecting this shortcut replaces the feature set in the list panel and details panel. When you access details from the package directly, the Package Manager window provides more information than when you access them from inside the feature set. For example, the package details view shows dependency information and any samples the package has.

## Package version overrides

Feature sets are collections of packages that work well together for a specific version of Unity, which means the Package Manager installs specific package versions that your feature set requires. However, there are a couple of reasons why the Package Manager might actually install a different version (override the requested version):

- Another package or feature set requires a different version of the same package and the [Package Manager resolved](upm-conflicts.md) the package version by overriding it.
- You requested a different package version and it didn’t conflict with the version that the feature set requires. In this case, a **Reset** button displays, which you can click to return to the version that the feature set requires (recommended).
  - **Note**: The **Reset** button displays only when the major or minor number in the package version changes. The **Reset** button doesn’t display when the patch number in the package version changes. For more information on semantic version schemes, refer to [Versioning](upm-semver.md).

If the Package Manager installs a version other than the one you requested, an information message explains the reason for the change.

## Additional resources

- [Details panel reference](upm-ui-details.md)
