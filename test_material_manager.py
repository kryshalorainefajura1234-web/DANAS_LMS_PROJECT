from Backend.material_manager import add_material, get_materials

add_material(
    1,
    "Lecture 1 Notes",
    "week1.pdf",
    "Uploads/PDFs/week1.pdf"
)

print(get_materials())