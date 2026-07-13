from fastapi import Depends, HTTPException, status

from app.dependencies import get_current_user


def admin_required(current_user=Depends(get_current_user)):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user


def employee_required(current_user=Depends(get_current_user)):

    if current_user.role != "Employee":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Employee access required"
        )

    return current_user


def support_required(current_user=Depends(get_current_user)):

    if current_user.role != "IT Support":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="IT Support access required"
        )

    return current_user


def admin_or_support(current_user=Depends(get_current_user)):

    if current_user.role not in [
        "Admin",
        "IT Support"
    ]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Unauthorized"
        )

    return current_user