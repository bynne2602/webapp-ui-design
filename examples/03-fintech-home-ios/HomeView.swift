// Ví dụ: màn hình Tổng quan app ngân hàng cá nhân (iOS, phone, fintech, preset fintech-trust).
// Entity: lay.feed, cmp.tab-bar, cmp.stat-tile, cmp.list, ptn.empty-state, ptn.error-state, ind.fintech, plt.ios-hig
// Token: Tokens/UIDTokens.swift (uid tokens export --to swiftui --preset fintech-trust)
// CHƯA build trên Xcode trong repo này — viết theo API SwiftUI iOS 17; xem README.md mục "Chưa kiểm".
import SwiftUI

struct Transaction: Identifiable {
    let id = UUID()
    let title: String
    let category: String
    let date: Date
    let amount: Decimal   // âm = chi, dương = thu
}

enum LoadState<T> { case loading, loaded(T), failed(String) }

@Observable final class HomeModel {
    var state: LoadState<[Transaction]> = .loading
    var balanceHidden = false
    let balance: Decimal = 48_250_000

    func load() async {
        state = .loading
        try? await Task.sleep(for: .milliseconds(600))
        state = .loaded([
            .init(title: "Lương tháng 11", category: "Thu nhập", date: .now, amount: 25_000_000),
            .init(title: "Siêu thị", category: "Ăn uống", date: .now.addingTimeInterval(-86_400), amount: -1_245_000),
            .init(title: "Tiền điện", category: "Hoá đơn", date: .now.addingTimeInterval(-172_800), amount: -820_000),
        ])
    }
}

// Định dạng theo locale vi-VN: 1.250.000 ₫, ngày dd/MM/yyyy — skill/references/vietnamese-ui.md
private let vnd: Decimal.FormatStyle.Currency = .currency(code: "VND").locale(Locale(identifier: "vi_VN")).precision(.fractionLength(0))

struct RootTabView: View {
    var body: some View {
        // plt.ios-hig: điều hướng chính bằng tab bar 3–5 mục, không hamburger
        TabView {
            NavigationStack { HomeView() }
                .tabItem { Label("Tổng quan", systemImage: "house") }
            NavigationStack { Text("Chuyển tiền") }
                .tabItem { Label("Chuyển tiền", systemImage: "arrow.left.arrow.right") }
            NavigationStack { Text("Thẻ") }
                .tabItem { Label("Thẻ", systemImage: "creditcard") }
            NavigationStack { Text("Tài khoản") }
                .tabItem { Label("Tài khoản", systemImage: "person.crop.circle") }
        }
        .tint(UIDColor.actionPrimary)
    }
}

struct HomeView: View {
    @State private var model = HomeModel()

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: UIDSpace.s6) {
                balanceCard
                statTiles
                transactions
            }
            .padding(.horizontal, UIDSpace.s4)
            .padding(.vertical, UIDSpace.s4)
        }
        .background(UIDColor.bgDefault)
        .navigationTitle("Tổng quan")
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Button { } label: { Image(systemName: "bell") }
                    .accessibilityLabel("Thông báo")
            }
        }
        .refreshable { await model.load() }     // ptn.pull-to-refresh
        .task { await model.load() }
    }

    // MARK: số dư — có nút ẩn số (trust signal ngành tài chính)
    private var balanceCard: some View {
        VStack(alignment: .leading, spacing: UIDSpace.s2) {
            HStack {
                Text("Số dư khả dụng").font(.subheadline).foregroundStyle(UIDColor.textMuted)
                Spacer()
                Button {
                    model.balanceHidden.toggle()
                } label: {
                    Image(systemName: model.balanceHidden ? "eye.slash" : "eye")
                        .frame(minWidth: 44, minHeight: 44)       // a11y.target-size: 44pt
                }
                .accessibilityLabel(model.balanceHidden ? "Hiện số dư" : "Ẩn số dư")
            }
            Text(model.balanceHidden ? "••••••• ₫" : model.balance.formatted(vnd))
                .font(.largeTitle.weight(.bold).monospacedDigit())
                .foregroundStyle(UIDColor.textDefault)
                .contentTransition(.numericText())
            Text("TK thanh toán ••• 6789").font(.footnote).foregroundStyle(UIDColor.textSubtle)
        }
        .padding(UIDSpace.s4)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(UIDColor.surfaceRaised, in: RoundedRectangle(cornerRadius: UIDRadius.lg))
        .accessibilityElement(children: .combine)
    }

    // MARK: cmp.stat-tile — delta có ▲▼ và dấu, không chỉ dựa vào màu (anti.color-only-status)
    private var statTiles: some View {
        HStack(spacing: UIDSpace.s3) {
            StatTile(label: "Thu tháng này", value: 25_000_000, delta: 4.2)
            StatTile(label: "Chi tháng này", value: 9_830_000, delta: -6.5)
        }
    }

    @ViewBuilder private var transactions: some View {
        Text("Giao dịch gần đây").font(.title3.weight(.semibold))
        switch model.state {
        case .loading:
            ForEach(0..<3, id: \.self) { _ in
                RoundedRectangle(cornerRadius: UIDRadius.md).fill(UIDColor.surfaceSunken).frame(height: 56)
            }
            .redacted(reason: .placeholder)
            .accessibilityLabel("Đang tải giao dịch")
        case .failed(let msg):
            // ptn.error-state: nói chuyện gì xảy ra + cách thử lại
            ContentUnavailableView {
                Label("Không tải được giao dịch", systemImage: "wifi.exclamationmark")
            } description: { Text(msg) } actions: {
                Button("Thử lại") { Task { await model.load() } }.buttonStyle(.borderedProminent)
            }
        case .loaded(let items) where items.isEmpty:
            ContentUnavailableView("Chưa có giao dịch", systemImage: "tray",
                                   description: Text("Giao dịch đầu tiên của bạn sẽ hiện ở đây."))
        case .loaded(let items):
            VStack(spacing: 0) {
                ForEach(items) { tx in
                    TransactionRow(tx: tx)
                    if tx.id != items.last?.id { Divider().padding(.leading, UIDSpace.s12) }
                }
            }
            .background(UIDColor.surfaceRaised, in: RoundedRectangle(cornerRadius: UIDRadius.lg))
        }
    }
}

struct StatTile: View {
    let label: String
    let value: Decimal
    let delta: Double

    var body: some View {
        let up = delta >= 0
        VStack(alignment: .leading, spacing: UIDSpace.s1) {
            Text(label).font(.footnote).foregroundStyle(UIDColor.textMuted)
            Text(value.formatted(vnd)).font(.headline.monospacedDigit()).minimumScaleFactor(0.7).lineLimit(1)
            Text("\(up ? "▲ +" : "▼ −")\(abs(delta).formatted(.number.precision(.fractionLength(1)).locale(Locale(identifier: "vi_VN"))))%")
                .font(.caption.weight(.semibold))
                .foregroundStyle(up ? UIDColor.statusSuccessText : UIDColor.statusDangerText)
        }
        .padding(UIDSpace.s3)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(UIDColor.surfaceRaised, in: RoundedRectangle(cornerRadius: UIDRadius.md))
        .accessibilityElement(children: .combine)
        .accessibilityValue(Text("\(up ? "tăng" : "giảm") \(abs(delta).formatted(.number.precision(.fractionLength(1)))) phần trăm so với tháng trước"))
    }
}

struct TransactionRow: View {
    let tx: Transaction
    var body: some View {
        let income = tx.amount > 0
        HStack(spacing: UIDSpace.s3) {
            Image(systemName: income ? "arrow.down.left" : "arrow.up.right")
                .frame(width: 36, height: 36)
                .background(UIDColor.surfaceSunken, in: Circle())
                .accessibilityHidden(true)
            VStack(alignment: .leading, spacing: 2) {
                Text(tx.title).font(.body)
                Text("\(tx.category) · \(tx.date.formatted(.dateTime.day().month(.twoDigits).year().locale(Locale(identifier: "vi_VN"))))")
                    .font(.footnote).foregroundStyle(UIDColor.textMuted)
            }
            Spacer()
            // ind.fintech: không làm tròn số tiền; có dấu +/− rõ ràng
            Text((income ? "+" : "−") + magnitude(tx.amount).formatted(vnd))
                .font(.body.monospacedDigit().weight(.semibold))
                .foregroundStyle(income ? UIDColor.statusSuccessText : UIDColor.textDefault)
        }
        .padding(.horizontal, UIDSpace.s3)
        .frame(minHeight: 56)
        .accessibilityElement(children: .combine)
    }
}

private func magnitude(_ d: Decimal) -> Decimal { d < 0 ? -d : d }

#Preview { RootTabView() }
