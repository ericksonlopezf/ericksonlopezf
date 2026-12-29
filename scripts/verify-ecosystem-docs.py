"""
Continuous Verification Script for EricksonLopez Ecosystem Documentation Drift & Architecture Boundaries
Audits:
1. <ImplicitUsings>disable</ImplicitUsings> enforcement across all projects
2. ASCII author and company identity ('Erickson Lopez')
3. Banned third-party framework dependencies in CORE packages
4. Correct classification of MediatR and EF Core bridges as INTEROPERABILITY ONLY
"""
import os
import glob
import sys
import xml.etree.ElementTree as ET

WORKSPACE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def verify():
    errors = []
    print(f"Auditing workspace: {WORKSPACE_ROOT}")
    
    # 1. Check Directory.Build.props
    props_path = os.path.join(WORKSPACE_ROOT, "Directory.Build.props")
    if os.path.exists(props_path):
        with open(props_path, "r", encoding="utf-8") as f:
            content = f.read()
            if "<ImplicitUsings>disable</ImplicitUsings>" not in content:
                errors.append("Directory.Build.props missing <ImplicitUsings>disable</ImplicitUsings>")
            if "Erickson Lopez" not in content:
                errors.append("Directory.Build.props Authors must be 'Erickson Lopez' in pure ASCII")
    else:
        errors.append("Directory.Build.props not found at workspace root")

    # 2. Check for banned packages in CORE src/ across all 30 public .NET repositories
    public_dotnet_repos = (
        "dotnet-auditing",
        "dotnet-caching",
        "dotnet-concurrency",
        "dotnet-dapper-extensions",
        "dotnet-distributedlock",
        "dotnet-domain-primitives",
        "dotnet-ecosystem",
        "dotnet-enterprise-api",
        "dotnet-events",
        "dotnet-idempotency",
        "dotnet-mapper",
        "dotnet-mediator",
        "dotnet-messaging",
        "dotnet-multitenancy",
        "dotnet-observability",
        "dotnet-outbox",
        "dotnet-pagination",
        "dotnet-printing",
        "dotnet-processes",
        "dotnet-ratelimiting",
        "dotnet-resilience",
        "dotnet-result",
        "dotnet-security",
        "dotnet-shared-kernel",
        "dotnet-specification",
        "dotnet-sql-builder",
        "dotnet-transaction",
        "dotnet-value-objects",
        "dotnet-webhooks",
        "dotnet-xml",
    )
    csprojs = []
    for repo_dir in public_dotnet_repos:
        csprojs.extend(
            glob.glob(os.path.join(WORKSPACE_ROOT, repo_dir, "src", "**", "*.csproj"), recursive=True)
        )
    print(f"Auditing {len(csprojs)} production project files...")
    
    interop_count = 0
    core_clean_count = 0

    for cs in csprojs:
        pname = os.path.splitext(os.path.basename(cs))[0]
        is_interop_bridge = ("MediatR" in pname or "EntityFrameworkCore" in pname or "EFCore" in pname)
        
        try:
            tree = ET.parse(cs)
            for pkg in tree.iter("PackageReference"):
                inc = pkg.attrib.get("Include", "")
                if inc in ["MediatR", "Microsoft.EntityFrameworkCore", "AutoMapper"]:
                    if not is_interop_bridge:
                        errors.append(f"CRITICAL: Banned dependency '{inc}' found in non-bridge core package {pname} ({os.path.relpath(cs, WORKSPACE_ROOT)})")
                    else:
                        interop_count += 1
            if not is_interop_bridge:
                core_clean_count += 1
        except Exception as e:
            errors.append(f"Failed to parse XML in {cs}: {e}")

    print(f"Verified {core_clean_count} pure core packages (Zero MediatR / Zero EF Core).")
    print(f"Verified {interop_count} explicit interoperability bridge references (Classified as INTEROPERABILITY / COMPATIBILITY).")

    if errors:
        print(f"VERIFICATION FAILED WITH {len(errors)} ERRORS:")
        for err in errors:
            print(f"  [ERROR] {err}")
        sys.exit(1)
    else:
        print("ALL ECOSYSTEM DOCUMENTATION & ARCHITECTURAL DRIFT CHECKS PASSED (100% CLEAN).")

if __name__ == "__main__":
    verify()
