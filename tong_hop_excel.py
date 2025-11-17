import streamlit as st
import pandas as pd
from io import BytesIO


def main():
    st.title("Tổng hợp dữ liệu từ nhiều file Excel")
    st.write("Chọn **từ 1 đến 3 (hoặc nhiều hơn)** file Excel để gộp lại thành một bảng.")

    # Upload nhiều file Excel
    uploaded_files = st.file_uploader(
        "Chọn file Excel (.xlsx)",
        type=["xlsx"],
        accept_multiple_files=True,
    )

    if not uploaded_files:
        st.info("Vui lòng chọn ít nhất 1 file Excel để tổng hợp.")
        return

    if st.button("Tổng hợp dữ liệu"):
        all_dfs = []

        for f in uploaded_files:
            try:
                df = pd.read_excel(f)
                # Thêm cột nguồn file để dễ kiểm tra
                df["Nguon_file"] = f.name
                all_dfs.append(df)
            except Exception as e:
                st.error(f"Lỗi khi đọc file `{f.name}`: {e}")
                return

        if not all_dfs:
            st.warning("Không đọc được dữ liệu từ các file đã chọn.")
            return

        df_tong_hop = pd.concat(all_dfs, ignore_index=True)

        st.success(f"Đã tổng hợp xong {len(uploaded_files)} file.")
        st.subheader("Xem nhanh dữ liệu tổng hợp")
        st.dataframe(df_tong_hop)

        # Tạo file Excel trong bộ nhớ để cho tải xuống
        buffer = BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_tong_hop.to_excel(writer, index=False, sheet_name="TongHop")
        buffer.seek(0)

        st.download_button(
            label="📥 Tải file Excel tổng hợp",
            data=buffer,
            file_name="tong_hop_3_file.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )


if __name__ == "__main__":
    main()

