// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once

#include <QFile>
#include <QFileInfo>
#include <QSet>
#include <QStandardPaths>
#include <QString>

namespace NativeGlassApps
{
inline QString normalizedId(const QString &id)
{
    QString name = QFileInfo(id.trimmed()).fileName().toCaseFolded();
    if (name.endsWith(QLatin1String(".desktop"))) {
        name.chop(8);
    }
    return name;
}

inline QSet<QString> readList()
{
    const QString profile = QStandardPaths::locate(QStandardPaths::GenericDataLocation,
        QStringLiteral("glass-for-linux/native-apps.list"));
    QSet<QString> apps;
    QFile file(profile);
    if (!file.open(QIODevice::ReadOnly | QIODevice::Text)) {
        return apps;
    }

    while (!file.atEnd()) {
        const auto line = QString::fromUtf8(file.readLine()).trimmed();
        if (line.isEmpty() || line.startsWith(QLatin1Char('#'))) {
            continue;
        }
        const QString id = normalizedId(line);
        apps.insert(id);
        if (id.startsWith(QLatin1String("org.kde."))) {
            apps.insert(id.mid(8));
        }
    }
    return apps;
}

inline bool includes(const QSet<QString> &apps, const QString &primary, const QString &fallback)
{
    auto matches = [&apps](const QString &id) {
        return apps.contains(id) || apps.contains(normalizedId(id));
    };
    return matches(primary) || matches(fallback);
}
}
