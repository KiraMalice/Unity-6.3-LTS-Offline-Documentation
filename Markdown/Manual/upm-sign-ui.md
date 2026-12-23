---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-sign-ui.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-sign-ui.html"
source_sha256: 892e68556bde376b9ffdf3576bbe287e52982fba2aaffde804c7a23d90baf0d6
---

# Sign packages with the Package Manager window

Export and sign your Unity Package Manager (UPM) package so you can share it with others.

Starting with Unity 6.3, publishers can create a [signed package](upm-signature.md) directly from the Package Manager window. For other methods, refer to [Methods for signing packages](upm-sign-methods.md).

To sign a package from the Package Manager window:

1. Make sure you’re signed in to the Unity Hub.
2. Open the **Package Manager** Window.
3. Select the package you want to sign.
4. Select **Export**.

   ![The Package Manager window with the Export button for an editable package](../../uploads/Main/upm-ui-export.png)


   The Package Manager window with the Export button for an editable package

   **Note**: Another way to access the export dialog is with the menus. Go to the **Project** window and select the base folder for your package in the `Packages` folder. Open the **Assets** menu (or right-click your package folder) and select **Export As UPM Package**.
5. In the **Export Package** dialog that appears, open the **Authoring Org** menu and select the organization you want to associate this package with.

   **Note**: For large projects whose contributors span multiple organizations, be sure to select the wider organization (or company-wide organization). If that organization doesn’t exist yet, refer to [Considerations for companies with multiple organizations](upm-signature.md#multi-org).
6. Select a location to store the signed package and select **Select Folder** (Windows) or **Choose** (macOS).

   **Note**: If the package already exists in that location, a warning message prompts you to confirm overwriting the file.
7. When the export process completes, your file management application opens at the location you specified, showing you the newly created file. A confirmation message also displays in the **Console** window.

The export operation creates a tarball file (`.tgz`), which is a compressed archive file. This tarball file contains an encrypted file (`.attestation.p7m`), which contains the package signature.

## Additional resources

- [Introduction to package signatures](upm-signature.md)
- [Package creation](cus-pkg-lp.md)
- [Methods for signing packages](upm-sign-methods.md)
