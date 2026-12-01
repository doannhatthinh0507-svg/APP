                        else:
                            gd_moi = {**gd_ht, "ngay": ngay_sua, "loai": loai_sua, "so_tien": so_vnd_moi}
                            ds_moi = [gd_moi if g["id"] == id_gd_chon else g for g in st.session_state.giao_dich]
                            loi_gd = kiem_tra_giao_dich(ds_moi)
                            if loi_gd:
                                st.error(loi_gd)
                            else:
                                st.session_state.giao_dich = ds_moi
                                dong_bo_kkh()
                                st.session_state.thong_bao_demo = "Đã cập nhật giao dịch."
                                st.rerun()
                with b_xoa:
                    if nut_xoa_co_xac_nhan(f"del_gd_{id_gd_chon}", "Xóa giao dịch này"):
                        ds_moi = [g for g in st.session_state.giao_dich if g["id"] != id_gd_chon]
                        loi_gd = kiem_tra_giao_dich(ds_moi)
                        if loi_gd:
                            st.error(loi_gd)
                        else:
                            st.session_state.giao_dich = ds_moi
                            dong_bo_kkh()
                            st.rerun()

                st.divider()
                if nut_xoa_co_xac_nhan("del_all_gd", "Xóa toàn bộ giao dịch"):
                    st.session_state.giao_dich = []
                    dong_bo_kkh()
                    st.rerun()


# ============================================================
# E. PHÂN TÍCH (5 TABS GỌN: SO SÁNH, LÃI KÉP, LẠM PHÁT, BÁO CÁO, NGOẠI TỆ)
# ============================================================

elif trang == "Phân tích":

    st.markdown(
        f'<div class="page-header"><div>'
        f'<div class="page-title">{T("Phân tích")}</div>'
        f'<div class="page-sub">{T("So sánh phương án, tìm hiểu lãi kép và sức mua, rồi xem báo cáo danh mục.")}</div>'
        f'</div></div>',
        unsafe_allow_html=True
    )

    tab_sp, tab_lk, tab_lp, tab_bc, tab_nt = st.tabs([
        T("So sánh sản phẩm"),
        T("Tính lãi kép"),
        T("Lạm phát & Sức mua"),
        T("Báo cáo tài chính"),
        T("Quy đổi ngoại tệ"),
    ])

    # ---- TAB 1: SO SÁNH SẢN PHẨM ----
    with tab_sp:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
            a, b = st.columns(2, gap="large")
            with a:
                tien_goc = nhap_tien(
                    "Số tiền đầu tư", 100_000_000, "ss_goc",
                    muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                so_thang = st.selectbox(
                    T("Thời gian gửi"), [3, 6, 9, 12, 18, 24, 36],
                    index=3, format_func=lambda x: T(f"{x} tháng"), key="ss_ky"
                )
            with b:
                lai_ckh = st.number_input(T("Lãi suất có kỳ hạn (%/năm)"), min_value=0.0, max_value=100.0, value=5.5, step=0.1, key="ss_l_ckh")
                lai_kkh = st.number_input(T("Lãi suất không kỳ hạn (%/năm)"), min_value=0.0, max_value=100.0, value=0.5, step=0.1, key="ss_l_kkh")

        if st.button(T("So sánh hai sản phẩm"), type="primary", key="btn_cmp_prod"):
            if tien_goc <= 0:
                st.error(T("Số tiền gửi phải lớn hơn 0."))
            else:
                st.session_state.ket_qua_so_sanh = {
                    "goc": tien_goc,
                    "ckh": tinh_co_ky_han(tien_goc, lai_ckh, date.today(), so_thang, "Nhận lãi cuối kỳ", "Hàng tháng"),
                    "kkh": tinh_khong_ky_han(tien_goc, lai_kkh, date.today(), so_thang, [], [])
                }

        ss = st.session_state.ket_qua_so_sanh
        if ss:
            chenh = ss["ckh"]["tong_nhan"] - ss["kkh"]["so_du"]
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
                if chenh > 0:
                    st.success(f"{T('Gửi có kỳ hạn cao hơn')} **{dinh_dang_tien(chenh)}**.")
                elif chenh < 0:
                    st.info(f"{T('Gửi không kỳ hạn cao hơn')} **{dinh_dang_tien(-chenh)}**.")
                else:
                    st.info(T("Hai phương án có giá trị tương đương."))

                bang_du_lieu([
                    {
                        "Sản phẩm": ten,
                        "Tiền gốc": dinh_dang_tien(ss["goc"]),
                        "Tiền lãi": dinh_dang_tien(kq["tong_lai"]),
                        "Tổng giá trị": dinh_dang_tien(kq[khoa]),
                    }
                    for ten, kq, khoa in [
                        ("Tiết kiệm có kỳ hạn", ss["ckh"], "tong_nhan"),
                        ("Tiết kiệm không kỳ hạn", ss["kkh"], "so_du"),
                    ]
                ])

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ so sánh tổng giá trị nhận được")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                st.bar_chart(
                    {
                        T("Sản phẩm"): [T("Tiết kiệm có kỳ hạn"), T("Tiết kiệm không kỳ hạn")],
                        T("Tiền gốc"): [quy_doi(ss["goc"]), quy_doi(ss["goc"])],
                        T("Tiền lãi"): [quy_doi(ss["ckh"]["tong_lai"]), quy_doi(ss["kkh"]["tong_lai"])],
                    },
                    x=T("Sản phẩm"),
                    y=[T("Tiền gốc"), T("Tiền lãi")],
                    color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                    height=260
                )

    # ---- TAB 2: TÍNH LÃI KÉP ----
    with tab_lk:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
            a, b = st.columns(2, gap="large")
            with a:
                goc = nhap_tien(
                    "Số tiền gốc", 100_000_000, "ss_lai_goc",
                    muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                lai_nam = st.number_input(T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0, value=6.0, step=0.1, key="ss_lk_ls")
            with b:
                so_nam = st.number_input(T("Thời gian đầu tư (năm)"), min_value=0.5, max_value=100.0, value=5.0, step=0.5, key="ss_lk_nam")
                tan_suat = st.selectbox(
                    T("Tần suất nhập lãi"), [12, 4, 2, 1],
                    format_func=lambda x: T({12: "Hàng tháng", 4: "Hàng quý", 2: "6 tháng một lần", 1: "Hàng năm"}[x]),
                    key="ss_lk_ts"
                )

        lai_don = goc * (lai_nam / 100.0) * so_nam
        lai_kep = goc * (1.0 + (lai_nam / 100.0) / tan_suat) ** (tan_suat * so_nam) - goc
        with st.container(border=True):
            st.subheader(T("Kết quả mô phỏng"))
            the_chi_so([
                ("Tiền lãi đơn", dinh_dang_tien(lai_don)),
                ("Tiền lãi kép", dinh_dang_tien(lai_kep)),
                ("Chênh lệch", f"+{dinh_dang_tien(lai_kep - lai_don)}"),
            ])

        if goc > 0:
            so_buoc = max(4, int(round(so_nam * 2)))
            moc_nam = [round(so_nam * i / so_buoc, 2) for i in range(so_buoc + 1)]
            ds_don = [quy_doi(goc + goc * (lai_nam / 100.0) * t) for t in moc_nam]
            ds_kep = [quy_doi(goc * (1.0 + (lai_nam / 100.0) / tan_suat) ** (tan_suat * t)) for t in moc_nam]
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Tăng trưởng Lãi đơn vs Lãi kép theo thời gian")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Năm")
                st.line_chart(
                    {cot_x: moc_nam, T("Lãi đơn"): ds_don, T("Lãi kép"): ds_kep},
                    x=cot_x, y=[T("Lãi đơn"), T("Lãi kép")],
                    color=[MAU_BIEU_DO_PHU, MAU_BIEU_DO], height=265
                )

    # ---- TAB 3: LẠM PHÁT & SỨC MUA ----
    with tab_lp:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
            a, b = st.columns(2, gap="large")
            with a:
                goc_lp = nhap_tien(
                    "Số tiền gốc", 100_000_000, "lp_goc",
                    muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                ls_dn = st.number_input(
                    T("Lãi suất danh nghĩa (%/năm)"), min_value=0.0, max_value=100.0,
                    value=5.5, step=0.1, key="lp_ls_dn"
                )
            with b:
                ty_le_lp = st.number_input(
                    T("Tỷ lệ lạm phát dự kiến (%/năm)"), min_value=0.0, max_value=50.0,
                    value=LAM_PHAT_MAC_DINH, step=0.1, key="lp_ty_le"
                )
                so_nam_lp = st.number_input(
                    T("Thời gian đầu tư (năm)"), min_value=0.5, max_value=50.0,
                    value=5.0, step=0.5, key="lp_nam"
